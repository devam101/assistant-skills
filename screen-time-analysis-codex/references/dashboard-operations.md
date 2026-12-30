# Local dashboard operations

Use Node.js 22 or newer. Choose an existing, private working directory outside the skill package. The commands take that directory explicitly. Use quoted paths when needed.

    node scripts/archive.mjs "WORKSPACE" "CAPTURE.json"
    node scripts/build.mjs "WORKSPACE"
    node scripts/status.mjs "WORKSPACE"

Archive writes one JSON record per ISO week under the workspace's history directory. Repeating the same capture leaves the record unchanged; a conflicting capture stops before replacing it. Build creates a standalone dashboard in that workspace. Status lists valid weeks and the dashboard SHA-256 without emitting account routing.

The generated HTML embeds the supplied captures. It is a private artifact until its data and audience have been reviewed. These commands do not deploy, upload, send email, or open a website. Use the runtime's privately configured project and explicitly authorized destination if delivery is requested. The template uses system fonts and omits the original hosted dashboard's automatic refresh.
