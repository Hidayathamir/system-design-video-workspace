from manim import *
import json

config.frame_height = 128 / 9
config.frame_width = 8

INK = "#EAF4F1"
MUTED = "#8DA7B0"
CYAN = "#72DCCD"
MINT = "#91E2BB"
AMBER = "#FFC781"
CORAL = "#FF8982"
PANEL = "#142434"


class QueueMechanism(Scene):
    def construct(self):
        timeline = json.load(open("timeline.json", encoding="utf-8"))
        self.camera.background_color = "#09111e"

        def text(s, size=23, color=INK, bold=False):
            return Text(
                s,
                font="Noto Sans",
                font_size=size,
                color=color,
                weight=BOLD if bold else NORMAL,
            )

        def box(w, h, color=CYAN, fill=PANEL):
            return RoundedRectangle(
                width=w,
                height=h,
                corner_radius=0.13,
                fill_color=fill,
                fill_opacity=1,
                stroke_color=color,
                stroke_width=2,
            )

        def card(label, detail, y, color=CYAN):
            return VGroup(
                box(5.8, 1.1, color),
                text(label, 21, color, True).move_to([-1.65, 0.16, 0]),
                text(detail, 18, INK).move_to([0.95, -0.13, 0]),
            ).move_to([0, y, 0])

        def at(i, offset=0):
            target = timeline[i]["start"] + offset
            if self.time < target:
                self.wait(target - self.time)

        def swap(old, new):
            self.play(ReplacementTransform(old, new), run_time=0.5)
            return new

        title = text("WHEN A WORKER CRASHES", 27, INK, True).move_to([0, 5.6, 0])
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.65)
        at(1)
        queue = card("QUEUE", "J-42  ·  reserve 1", 4.0)
        self.play(FadeIn(queue, shift=DOWN * 0.2), run_time=0.6)
        at(2)
        worker = card("WORKER A", "processing J-42", 2.25)
        arrow1 = Arrow([0, 3.35, 0], [0, 2.9, 0], color=CYAN, buff=0, stroke_width=3)
        self.play(GrowArrow(arrow1), FadeIn(worker, shift=DOWN * 0.15), run_time=0.7)
        at(3)
        visibility = text("HIDDEN  ·  30s", 21, AMBER, True).move_to([0, 3.1, 0])
        self.play(FadeOut(arrow1), FadeIn(visibility), run_time=0.5)
        at(4)
        database = card("INVENTORY", "stock   10 → 9", 0.45, MINT)
        arrow2 = Arrow([0, 1.58, 0], [0, 1.12, 0], color=MINT, buff=0, stroke_width=3)
        self.play(GrowArrow(arrow2), FadeIn(database, shift=DOWN * 0.15), run_time=0.7)
        at(5)
        crashed = card("WORKER A", "CRASHED  ·  no ACK", 2.25, CORAL)
        worker = swap(worker, crashed)
        self.play(FadeOut(arrow2), run_time=0.3)
        at(6)
        visible = text("TIMEOUT  →  VISIBLE", 20, AMBER, True).move_to(visibility)
        visibility = swap(visibility, visible)
        at(7)
        newworker = card("WORKER B", "receives J-42 again", 2.25, AMBER)
        worker = swap(worker, newworker)
        bad = card("INVENTORY", "stock   9 → 8  ✕", 0.45, CORAL)
        database = swap(database, bad)
        warning = text("ONE JOB  ·  TWO EFFECTS", 23, CORAL, True).move_to(
            [0, -0.65, 0]
        )
        self.play(FadeIn(warning), run_time=0.4)
        at(8)
        self.play(
            FadeOut(VGroup(queue, worker, database, visibility, warning)), run_time=0.7
        )
        reset = text("REWIND: MAKE RETRIES SAFE", 25, AMBER, True).move_to([0, 4.5, 0])
        self.play(FadeIn(reset), run_time=0.5)
        at(9)
        identity = VGroup(
            box(5.8, 0.95, CYAN),
            text("JOB ID", 21, MUTED, True).move_to([-1.65, 0, 0]),
            text("J-42", 27, CYAN, True).move_to([0.7, 0, 0]),
        )
        identity.move_to([0, 3.25, 0])
        table = VGroup(
            box(5.8, 1.05, MINT),
            text("COMPLETED JOBS", 21, MINT, True).move_to([0, 0.17, 0]),
            text("job_id must be unique", 18, MUTED).move_to([0, -0.23, 0]),
        )
        table.move_to([0, 1.8, 0])
        self.play(FadeIn(identity), FadeIn(table, shift=UP * 0.1), run_time=0.7)
        at(10)
        txn = VGroup(
            box(6.05, 1.7, AMBER),
            text("ONE DATABASE TRANSACTION", 19, AMBER, True).move_to([0, 0.55, 0]),
            text("1  INSERT completed: J-42", 20, INK).move_to([0, 0.08, 0]),
            text("2  UPDATE stock: 10 → 9", 20, INK).move_to([0, -0.43, 0]),
        )
        txn.move_to([0, -0.05, 0])
        self.play(FadeIn(txn, shift=UP * 0.12), run_time=0.6)
        at(11)
        commit = text("COMMIT BOTH  →  THEN ACK", 21, MINT, True).move_to([0, -1.43, 0])
        self.play(FadeIn(commit), run_time=0.5)
        at(12)
        fail = text("COMMITTED  ·  CRASH BEFORE ACK", 20, CORAL, True).move_to(commit)
        commit = swap(commit, fail)
        at(13)
        self.play(FadeOut(txn), FadeOut(commit), run_time=0.4)
        match = VGroup(
            box(5.8, 1.35, AMBER),
            text("J-42 ALREADY EXISTS", 22, AMBER, True).move_to([0, 0.22, 0]),
            text("unique constraint rejects insert", 18, INK).move_to([0, -0.22, 0]),
        )
        match.move_to([0, -0.05, 0])
        self.play(FadeIn(match), run_time=0.6)
        at(14)
        safe = text("SKIP UPDATE  ·  ACK  ·  STOCK = 9", 20, MINT, True).move_to(
            [0, -1.3, 0]
        )
        self.play(FadeIn(safe), run_time=0.5)
        at(15)
        self.play(FadeOut(VGroup(identity, table, match, safe, reset)), run_time=0.5)
        assumption_title = text("WHAT MUST BE TRUE", 25, CYAN, True).move_to(
            [0, 4.15, 0]
        )
        assumptions = (
            VGroup(
                text("Stable job ID across retries", 22),
                text("Durable atomic database commit", 22),
                text("Keep IDs for the full retry window", 21),
            )
            .arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            .move_to([0, 2.65, 0])
        )
        self.play(
            FadeIn(assumption_title), FadeIn(assumptions, shift=UP * 0.1), run_time=0.6
        )
        at(16)
        limit = VGroup(
            box(6.0, 1.55, AMBER),
            text("EXTERNAL API ≠ DATABASE", 21, AMBER, True).move_to([0, 0.4, 0]),
            text("Use an idempotency key, or an outbox", 18).move_to([0, -0.05, 0]),
            text("plus an idempotent receiver.", 18).move_to([0, -0.4, 0]),
        )
        limit.move_to([0, 0.3, 0])
        self.play(FadeIn(limit), run_time=0.6)
        at(17)
        self.play(FadeOut(VGroup(assumptions, assumption_title, limit)), run_time=0.5)
        ttitle = text("VISIBILITY TIMEOUT", 26, AMBER, True).move_to([0, 4.2, 0])
        short = VGroup(
            box(5.8, 1.2, CORAL),
            text("SHORT", 23, CORAL, True).move_to([-1.9, 0, 0]),
            text("fast recovery\nmore overlap", 19).move_to([0.75, 0, 0]),
        )
        short.move_to([0, 2.85, 0])
        long = VGroup(
            box(5.8, 1.2, CYAN),
            text("LONG", 23, CYAN, True).move_to([-1.9, 0, 0]),
            text("less premature retry\nslower recovery", 19).move_to([0.75, 0, 0]),
        )
        long.move_to([0, 1.3, 0])
        self.play(FadeIn(ttitle), FadeIn(short), FadeIn(long), run_time=0.7)
        at(18)
        final = text(
            "EXTEND FOR LONG JOBS\nSTILL EXPECT DUPLICATES", 21, MINT, True
        ).move_to([0, -0.35, 0])
        self.play(FadeIn(final), run_time=0.5)
        end = timeline[-1]["start"] + timeline[-1]["duration"] + 0.8
        if self.time < end:
            self.wait(end - self.time)
