# Calls in scenes

A `+call` goes into the scene's log as a phone message when everyone on the call is in that scene, so people in
different rooms can phone or text each other and the log has it. A call to anyone outside the scene stays out of the
log. A bridge between [`calls`](../calls/) and the `scene` package: it taps the call feed, and it adds a `+help` topic
to each.
