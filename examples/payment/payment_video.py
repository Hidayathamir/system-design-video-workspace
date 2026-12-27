import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from shared.youtube_design import *


class PaymentVideo(Scene):
    def construct(self):
        timeline = json.loads(
            (Path(__file__).resolve().parent / "payment-timeline.json").read_text()
        )
        self.camera.background_color = "#080B10"
        ink, teal, gold, coral = "#E7E8E2", "#62D6CA", "#F3C36B", "#F48379"

        def text(value, size=26, color=ink):
            return Text(value, font="Noto Sans", font_size=size, color=color)

        def wait_for(index):
            delay = timeline[index]["start"] - self.time
            if delay > 0:
                self.wait(delay)

        def box(value, color=ink, width=1.9):
            frame = RoundedRectangle(
                width=width,
                height=0.85,
                corner_radius=0.09,
                stroke_color=color,
                stroke_width=2.3,
            )
            return VGroup(frame, text(value, 22, color).move_to(frame))

        title = text("COULD JOHN PAY TWICE?", 28).move_to([0, 4.5, 0])
        line = Line([-2.7, 4.15, 0], [2.7, 4.15, 0], color=teal)
        self.play(Write(title), Create(line), run_time=0.9)
        app = box("JOHN'S APP", teal).move_to([-2, 1.45, 0])
        provider = box("PAYMENTS").move_to([2, 1.45, 0])
        request = Arrow(
            app.get_right(), provider.get_left(), buff=0.1, color=ink, stroke_width=2
        )
        self.play(Create(app), Create(provider), GrowArrow(request), run_time=1.0)
        charged = text("CHARGED ✓", 24, teal).move_to([1.9, 0.55, 0])
        lost = text("RESPONSE LOST", 24, coral).move_to([0, -0.25, 0])
        self.play(Write(charged), Write(lost), run_time=0.9)

        wait_for(1)
        risk = text("RETRY = SECOND CHARGE?", 24, coral).move_to([0, -1.15, 0])
        self.play(Write(risk), run_time=0.7)

        wait_for(2)
        self.play(FadeOut(VGroup(lost, risk, charged, request)), run_time=0.5)
        key = box("PURCHASE ID: A17", gold, width=3.5).move_to([0, 0.1, 0])
        self.play(Create(key), run_time=0.8)
        first = Arrow(
            app.get_right(), provider.get_left(), buff=0.1, color=gold, stroke_width=2
        )
        self.play(GrowArrow(first), run_time=0.6)

        wait_for(3)
        again = text("RETRY: SAME ID A17", 25, gold).move_to([0, -0.65, 0])
        self.play(Write(again), run_time=0.7)

        wait_for(4)
        result = text("SAME RESULT · NO NEW CHARGE", 23, teal).move_to([0, -1.18, 0])
        self.play(Write(result), run_time=0.8)

        wait_for(5)
        self.play(
            FadeOut(VGroup(app, provider, first, key, again, result)), run_time=0.5
        )
        term = (
            VGroup(text("SAME REQUEST ID", 26, gold), text("IDEMPOTENCY KEY", 29, teal))
            .arrange(DOWN, buff=0.45)
            .move_to([0, 0.9, 0])
        )
        self.play(Write(term), run_time=0.9)

        wait_for(6)
        self.play(FadeOut(term), run_time=0.4)
        server = box("YOUR SERVER", teal, 2.2).move_to([-1.85, 1.1, 0])
        processor = box("PROVIDER", gold, 2.0).move_to([1.9, 1.1, 0])
        both = text("BOTH MUST HANDLE RETRIES", 23).move_to([0, -0.05, 0])
        self.play(Create(server), Create(processor), Write(both), run_time=1.0)

        wait_for(7)
        caution = text("DATABASE KEY ALONE IS NOT ENOUGH", 21, coral).move_to(
            [0, -0.9, 0]
        )
        self.play(Write(caution), run_time=0.8)

        wait_for(8)
        self.play(FadeOut(VGroup(server, processor, both, caution)), run_time=0.5)
        lesson = (
            VGroup(
                text("DON'T AVOID RETRIES", 26, coral),
                text("MAKE RETRIES SAFE", 26, teal),
            )
            .arrange(DOWN, buff=0.45)
            .move_to([0, 1.0, 0])
        )
        self.play(Write(lesson), run_time=0.9)
        end = timeline[-1]["start"] + timeline[-1]["duration"] + 0.5
        if self.time < end:
            self.wait(end - self.time)
