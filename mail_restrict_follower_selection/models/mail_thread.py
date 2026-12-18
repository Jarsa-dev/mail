from odoo import fields, models


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    # The domain is returned as a string so it only restricts the partners offered
    # in the web client. The ORM checks a list domain each time the field is
    # assigned, its compute included, which fails on records followed by partners
    # outside the domain (followers added before the restriction, or subscribed
    # automatically like the creator of the record).
    message_partner_ids = fields.Many2many(
        domain=lambda thread: str(
            thread.env[
                "mail.followers.edit"
            ]._mail_restrict_follower_selection_get_domain(thread._name)
        )
    )
