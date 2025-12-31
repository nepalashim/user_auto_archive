from odoo import models, fields, api

class UserAutoArchiveLog(models.Model):
    _name = 'user.auto.archive.log'
    _description = 'User Auto-Archive Log'
    _order = 'date desc'

    user_id = fields.Many2one(
        'res.users', string='User', required=True, ondelete='cascade'
    )
    action_type = fields.Selection(
        [('auto', 'Auto Archive'), ('manual', 'Manual Unarchive')],
        string='Action Type', required=True
    )
    performed_by = fields.Many2one(
        'res.users', string='Performed By', default=lambda self: self.env.user
    )
    date = fields.Datetime(string='Action Date', default=fields.Datetime.now)
    notes = fields.Text(string='Notes')
