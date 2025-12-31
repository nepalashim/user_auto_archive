# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.http import request
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)


class UserLoginActivity(models.Model):
    """
    Tracks user login activity without relying on res.users.last_login.
    This model provides proof that a user has logged in at least once
    and records the most recent confirmed login activity.
    """
    _name = 'user.login.activity'
    _description = 'User Login Activity'
    _rec_name = 'user_id'
    _order = 'last_activity_at desc'

    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        ondelete='cascade',
        index=True
    )

    first_login_at = fields.Datetime(
        string='First Login At',
        readonly=True
    )

    last_activity_at = fields.Datetime(
        string='Last Activity At',
        readonly=True,
        index=True
    )

    login_count = fields.Integer(
        string='Login Count',
        default=0,
        readonly=True
    )

    inactivity_days = fields.Integer(
        string='Inactivity Days',
        compute='_compute_inactivity_days',
        store=False
    )

    is_active_user = fields.Boolean(
        string='User Active',
        compute='_compute_is_active_user',
        store=False
    )

    _sql_constraints = [
        (
            'unique_user_activity',
            'unique(user_id)',
            'Each user can have only one login activity record.'
        )
    ]

    # ---------------------------------------------------------------------
    # COMPUTE METHODS
    # ---------------------------------------------------------------------

    @api.depends('last_activity_at')
    def _compute_inactivity_days(self):
        """Compute inactivity days based on last activity timestamp."""
        now = fields.Datetime.now()
        for record in self:
            if record.last_activity_at:
                delta = now - record.last_activity_at
                record.inactivity_days = delta.days
            else:
                record.inactivity_days = 0

    @api.depends('user_id.active')
    def _compute_is_active_user(self):
        """Reflect whether the related user is currently active."""
        for record in self:
            record.is_active_user = bool(record.user_id and record.user_id.active)

    # ---------------------------------------------------------------------
    # CORE BUSINESS METHOD
    # ---------------------------------------------------------------------

    @api.model
    def track_login_activity(self, user):
        """
        Called after a successful user login.
        Creates or updates login activity safely.

        :param user: res.users record
        """
        if not user:
            return False

        # Avoid tracking public / portal users defensively
        if user.share:
            return False

        activity = self.search([('user_id', '=', user.id)], limit=1)
        now = fields.Datetime.now()

        if not activity:
            # First time ever login
            self.create({
                'user_id': user.id,
                'first_login_at': now,
                'last_activity_at': now,
                'login_count': 1,
            })
            _logger.info(
                "User login activity created for user %s (ID %s)",
                user.login, user.id
            )
        else:
            # Subsequent login
            values = {
                'last_activity_at': now,
                'login_count': activity.login_count + 1,
            }

            # Safety check: ensure first_login_at is always set
            if not activity.first_login_at:
                values['first_login_at'] = now

            activity.write(values)
            _logger.debug(
                "User login activity updated for user %s (ID %s)",
                user.login, user.id
            )

        return True
