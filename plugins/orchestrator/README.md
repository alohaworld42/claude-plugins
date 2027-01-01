# Orchestrator

A developer-workflow plugin for coordinating design, implementation and review with bounded parallel work. Its manifest describes the intended model roles and maximum parallel worker count; this catalog does not verify model availability or run any of the workflows.

Use the marketplace manifest and this plugin's own skill documentation as the source for intended behavior. Review them before enabling the plugin in a project. Require clear task ownership, an explicit review step and controlled scope. Do not treat a worker report as a verified result.

**Verification:** marketplace metadata is checked locally by the root checker. Model routing, runtime compatibility, cost and task completion are not verified by that check.
