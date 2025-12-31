from odoo import models, api, fields
from datetime import timedelta
import logging


_logger = logging.getLogger(__name__)


class ResUsers(models.Model):
    _inherit = 'res.users'


    exclude_from_auto_archive = fields.Boolean(
    string="Exclude from Auto-Archive",
    help="If enabled, this user will never be automatically archived by the inactivity cron job."
)


    @api.model
    def _login(self, db, login, password, user_agent_env):
        """
        Override core login method to hook into successful authentication.

        This method is called for ALL login mechanisms (web, RPC, API).
        We hook AFTER authentication succeeds.
        """
        uid = super()._login(db, login, password, user_agent_env)

        # uid is False if authentication failed
        if uid:
            try:
                user = self.browse(uid)

                # Track login activity safely
                self.env['user.login.activity'].sudo().track_login_activity(user)

            except Exception as e:
                # NEVER break login flow due to tracking issues
                _logger.error(
                    "Failed to track login activity for user %s: %s",
                    login, e
                )

        return uid

    @api.model
    def cron_auto_archive_inactive_users(self):
        """
        Automatically archive users who have been inactive
        for more than the configured number of days.
        """
        # Read inactivity threshold from system parameters
        days = int(
            self.env['ir.config_parameter'].sudo().get_param(
                'user_auto_archive.inactive_days', default=30
            )
        )

        cutoff_datetime = fields.Datetime.now() - timedelta(days=days)

        _logger.info(
            "Running auto-archive for users inactive since %s",
            cutoff_datetime
        )

        # Find eligible users
        users = self.search([
            ('active', '=', True),
            ('exclude_from_auto_archive', '=', False),
            ('id', '!=', self.env.ref('base.user_root').id),
            ('share', '=', False),
        ])

        for user in users:
            activity = self.env['user.login.activity'].search(
                [('user_id', '=', user.id)],
                limit=1
            )

            # Skip users who never logged in
            if not activity:
                continue

            if activity.last_login_at < cutoff_datetime:
                try:
                    user.sudo().write({'active': False})

                    #Audit Logs 
                    self.env['user.auto.archive.log'].sudo().create({
                        'user_id': user.id,
                        'action_type': 'auto',
                        'performed_by': self.env.user.id,  # usually system user running cron
                        'notes': f"User auto-archived after {days} days inactivity."
                    })


                    _logger.info(
                        "Archived user %s (inactive since %s)",
                        user.login,
                        activity.last_login_at
                    )

                except Exception as e:
                    _logger.error(
                        "Failed to archive user %s: %s",
                        user.login, e
                    )

    def action_unarchive_and_reset_activity(self):
        """
        Admin action to unarchive user and reset login activity
        """
        self.ensure_one()

        if not self.env.user.has_group('base.group_system'):
            raise PermissionError("Only administrators can unarchive users.")

        activity = self.env['user.login.activity'].search(
            [('user_id', '=', self.id)],
            limit=1
        )

        # Unarchive user
        self.sudo().write({'active': True})

        #Audit Logs
        self.env['user.auto.archive.log'].sudo().create({
            'user_id': self.id,
            'action_type': 'manual',
            'performed_by': self.env.user.id,
            'notes': "Manually unarchived and login activity reset by admin."
        })


        # Reset login activity timestamp
        if activity:
            activity.sudo().write({
                'last_login_at': fields.Datetime.now()
            })

        _logger.warning(
            "User %s was manually unarchived by admin %s",
            self.login,
            self.env.user.login
        )

        return True


    
