import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from shared.youtube_design import *


class PaymentMechanism(Scene):
    def construct(self):
        timeline = json.loads(
            (
                Path(__file__).resolve().parent / "payment-mechanism-timeline.json"
            ).read_text()
        )
        self.camera.background_color = "#09111e"
        ink, cyan, mint, amber, coral, muted = (
            "#EAF4F1",
            "#72DCCD",
            "#91E2BB",
            "#FFC781",
            "#FF8982",
            "#8DA7B0",
        )

        def txt(value, size=22, color=ink, weight=NORMAL):
            return Text(
                value, font="Noto Sans", font_size=size, color=color, weight=weight
            )

        def wait_until(t):
            if self.time < t:
                self.wait(t - self.time)

        def rounded(width, height, fill, stroke, radius=0.15):
            return RoundedRectangle(
                width=width,
                height=height,
                corner_radius=radius,
                fill_color=fill,
                fill_opacity=1,
                stroke_color=stroke,
                stroke_width=2,
            )

        def packet(title, color):
            bg = rounded(1.52, 0.64, "#15283a", color, 0.10)
            key = txt("KEY 123", 15, color, BOLD).shift(UP * 0.12)
            caption = txt(title, 12, ink).shift(DOWN * 0.14)
            return VGroup(bg, key, caption)

        heading = txt("ONE PAYMENT. SAFE RETRY.", 28, ink, BOLD).move_to([0, 5.2, 0])
        sub = txt("A PROVIDER-SIDE IDEMPOTENCY KEY", 16, muted).move_to([0, 4.75, 0])
        line = Line([-3.05, 4.48, 0], [3.05, 4.48, 0], color="#27424b", stroke_width=2)
        self.add(heading, sub, line)

        server = VGroup(
            rounded(2.1, 1.18, "#14283a", cyan),
            txt("SERVER", 21, cyan, BOLD).shift(UP * 0.2),
            txt("our system", 15, muted).shift(DOWN * 0.2),
        ).move_to([-2.25, 3.35, 0])
        provider = VGroup(
            rounded(2.1, 1.18, "#1a302e", mint),
            txt("PROVIDER", 21, mint, BOLD).shift(UP * 0.2),
            txt("payment API", 15, muted).shift(DOWN * 0.2),
        ).move_to([2.25, 3.35, 0])
        self.play(
            FadeIn(server, shift=LEFT * 0.2),
            FadeIn(provider, shift=RIGHT * 0.2),
            run_time=0.7,
        )
        path = DashedLine(
            [-1.12, 3.35, 0], [1.12, 3.35, 0], color="#58747c", stroke_width=2
        )
        self.play(Create(path), run_time=0.3)

        wait_until(timeline[0]["start"] + 0.9)
        request = packet("$50 PAYMENT", cyan).move_to([-1.13, 2.48, 0])
        self.play(FadeIn(request, shift=RIGHT * 0.15), run_time=0.3)
        self.play(request.animate.move_to([1.13, 2.48, 0]), run_time=1.3)
        self.play(FadeOut(request, shift=RIGHT * 0.25), run_time=0.25)

        wait_until(timeline[1]["start"])
        panel = rounded(6.0, 2.5, "#111e2b", "#41585e", 0.20).move_to([0, 0.45, 0])
        label = txt("PROVIDER'S SAVED RECORD", 18, muted, BOLD).move_to([-1.0, 1.30, 0])
        rule = Line([-2.65, 1.03, 0], [2.65, 1.03, 0], color="#334950", stroke_width=2)
        key = txt("KEY", 17, muted).move_to([-2.1, 0.55, 0])
        keyvalue = txt("123", 27, amber, BOLD).move_to([-0.8, 0.55, 0])
        amount_label = txt("AMOUNT", 17, muted).move_to([0.6, 0.55, 0])
        amount = txt("$50", 27, ink, BOLD).move_to([1.85, 0.55, 0])
        status = txt("PROCESSING", 19, amber, BOLD).move_to([-1.5, -0.25, 0])
        count_title = txt("CHARGES", 15, muted).move_to([1.4, -0.16, 0])
        count = txt("0", 29, ink, BOLD).move_to([2.3, -0.22, 0])
        panel_group = VGroup(
            panel,
            label,
            rule,
            key,
            keyvalue,
            amount_label,
            amount,
            status,
            count_title,
            count,
        )
        self.play(
            FadeIn(panel, shift=DOWN * 0.15), FadeIn(label), Create(rule), run_time=0.5
        )
        self.play(
            FadeIn(key),
            FadeIn(keyvalue, shift=UP * 0.15),
            FadeIn(amount_label),
            FadeIn(amount),
            FadeIn(status),
            FadeIn(count_title),
            FadeIn(count),
            run_time=0.6,
        )
        paid = txt("SUCCEEDED", 19, mint, BOLD).move_to(status)
        one = txt("1", 29, mint, BOLD).move_to(count)
        self.play(
            Transform(status, paid),
            Transform(count, one),
            Indicate(amount, color=mint),
            run_time=0.75,
        )

        wait_until(timeline[2]["start"])
        reply = packet("SUCCESS", mint).move_to([1.12, 2.48, 0])
        self.play(FadeIn(reply), run_time=0.15)
        self.play(reply.animate.move_to([0.15, 2.48, 0]), run_time=0.65)
        cross = VGroup(
            Line([-0.15, 2.21, 0], [0.25, 2.72, 0], color=coral, stroke_width=5),
            Line([-0.15, 2.72, 0], [0.25, 2.21, 0], color=coral, stroke_width=5),
        )
        lost = txt("REPLY LOST", 17, coral, BOLD).move_to([0, 1.86, 0])
        self.play(FadeOut(reply, scale=0.4), Create(cross), Write(lost), run_time=0.45)
        unsure = txt("OUTCOME UNKNOWN", 16, amber, BOLD).move_to([-2.25, 2.45, 0])
        self.play(FadeIn(unsure), run_time=0.35)

        wait_until(timeline[3]["start"])
        self.play(FadeOut(cross), FadeOut(lost), run_time=0.3)
        retry = packet("RETRY  $50", amber).move_to([-1.13, 2.48, 0])
        self.play(FadeIn(retry, shift=RIGHT * 0.15), run_time=0.25)
        self.play(retry.animate.move_to([1.13, 2.48, 0]), run_time=1.35)
        self.play(FadeOut(retry, shift=RIGHT * 0.2), run_time=0.25)

        wait_until(timeline[4]["start"])
        keyring = SurroundingRectangle(
            keyvalue, color=amber, buff=0.14, corner_radius=0.08
        )
        self.play(Create(keyring), Indicate(keyvalue, color=amber), run_time=0.65)
        match = txt("MATCH FOUND", 19, amber, BOLD).move_to([0, -1.35, 0])
        self.play(Write(match), run_time=0.45)
        result = packet("SAVED RESULT", mint).move_to([1.12, 2.48, 0])
        self.play(FadeIn(result), run_time=0.2)
        self.play(result.animate.move_to([-1.12, 2.48, 0]), run_time=1.15)
        self.play(FadeOut(result), FadeOut(unsure), run_time=0.25)
        confirmed = txt("RESULT RECEIVED", 16, mint, BOLD).move_to([-2.25, 2.45, 0])
        self.play(FadeIn(confirmed), Indicate(count, color=mint), run_time=0.5)
        condition = txt("Requires provider support and a valid key", 16, muted).move_to(
            [0, -1.95, 0]
        )
        self.play(FadeIn(condition), run_time=0.5)
        last = timeline[-1]
        wait_until(last["start"] + last["duration"] + 0.4)
