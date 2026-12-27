# Queue crash explainer plan

**Goal:** Explain at-least-once queue delivery, duplicate inventory updates, and transactional deduplication.

**Narrative:** A stable job J-42 reserves one unit. The worker commits the update but crashes before acknowledging it. The queue hides the message until its visibility timeout ends, then redelivers it. A naive handler can reserve twice. Rewind and show an atomic transaction that inserts a uniquely constrained completed-job ID and updates stock together; a duplicate skips the update and is acknowledged.

**Visual design:** Portrait frame, dark reference palette, progressively revealed vertical queue and worker, then an inventory ledger and close-up transaction. Cyan denotes delivery, coral failure, amber timing and risk, mint committed safe state. Narration and captions have reserved space.

**Limits:** Stable job ID, transactional database, unique constraint, durable commit, acknowledge after commit. External effects require their own idempotency or an outbox plus an idempotent receiver; an outbox alone does not prevent duplicate delivery. Short visibility risks overlapping handlers; long visibility delays recovery; extensions help long jobs.

**Files:** `voice.py` generates measured Echo narration and captions. `scene.py` uses the timeline to animate the mechanism. FFmpeg combines them. Review sampled frames, audio streams, dimensions, timing, and available playback.
