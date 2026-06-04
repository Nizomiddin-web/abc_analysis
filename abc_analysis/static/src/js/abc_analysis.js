/** @odoo-module **/

import { registry } from "@web/core/registry";
import { download } from "@web/core/network/download";

// Register ABC export action handler
registry.category("actions").add("abc_analysis.export_excel", async (env, action) => {
    const analysisId = action.params?.analysis_id;
    if (!analysisId) return;
    try {
        await download({
            url: `/abc_analysis/export/${analysisId}`,
            data: {},
        });
    } catch (e) {
        console.error("ABC Analysis Excel export failed:", e);
    }
});
