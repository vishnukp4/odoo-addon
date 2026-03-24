/** @odoo-module **/

// import { PosOrder } from "@point_of_sale/app/models/pos_order";
// import { Order } from "@point_of_sale/app/store/models";
import { Order } from "@point_of_sale/app/models";
import { patch } from "@web/core/utils/patch";
patch(Order.prototype, {
    getWaitTime() {
        let lines = this.getOrderlines();
        let time = {};
        for (let i = 0; i < lines.length; i++) {
            let product = lines[i].getProduct();
            let chef = product.chef_id;
            let prep = product.prep_time;
            if (!time[chef]) {
                time[chef] = 0;
            }
            time[chef] = time[chef] + prep;
        }
        let values = Object.values(time);
        return Math.max(...values);
    }
}); 

