# Shared deployment guidance

## Canonical-route invariant

For a public PSX page or research app, a green responsive audit is insufficient deployment evidence.

Before reporting deployment success:

1. fetch the latest branch head;
2. confirm the canonical entry-point path exists at that head;
3. record the entry-point blob SHA;
4. load the live canonical URL and record its visible title;
5. then run responsive, keyboard, output, source-link and export checks;
6. verify at least one browser-saved export against its displayed receipt when a browser download path is available.

A cached route or audit iframe may continue to work after the current branch loses its canonical entry point. Treat repository-path verification and live-route verification as separate checks.

These are operational checks only. They do not validate scientific content, replace human source verification or release a project for publication or outreach.

