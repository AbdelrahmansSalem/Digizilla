from odoo import models, fields


class DigizillaTag(models.Model):
    _name = "digizilla.tag"
    _description = "Digizilla Tag"

    name = fields.Char(string="Name", required=True)


class Digizilla(models.Model):
    _name = "digizilla.digizilla"
    _description = "Digizilla"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Name", required=True, tracking=True)
    gender = fields.Selection(
        [("male", "Male"), ("female", "Female"), ("other", "Other")],
        string="Gender",
        tracking=True,
    )
    country_id = fields.Many2one("res.country", string="Country", tracking=True)
    joining_date = fields.Date(string="Joining Date", tracking=True)
    tag_ids = fields.Many2many("digizilla.tag", string="Tags", tracking=True)
    customer_ids = fields.Many2many(
        "res.partner",
        string="Customers",
        domain=[("customer_rank", ">", 0)],
        help="Select one or more existing customers",
        tracking=True,
    )
    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
        tracking=True,
    )
    notes = fields.Text(string="Notes", tracking=True)
    comments = fields.Char(string="Comments", tracking=True)
