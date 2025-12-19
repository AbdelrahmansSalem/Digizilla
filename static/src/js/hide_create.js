odoo.define('digizilla.hide_create', function (require) {
    "use strict";
    var FormRenderer = require('web.FormRenderer');

    FormRenderer.include({
        _renderHeaderButtons: function () {
            var res = this._super.apply(this, arguments);
            try {
                if (this.$el) {
                    // hide the Create button in form header if present
                    this.$('.o_form_button_create').hide();
                }
            } catch (e) {
                console.error('digizilla.hide_create error', e);
            }
            return res;
        },
    });
});
