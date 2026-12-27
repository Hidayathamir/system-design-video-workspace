from manim import *
from .visual_prototype import video_frame
import wave

config.pixel_width = 720
config.pixel_height = 1280
config.frame_width = 8
config.frame_height = 14.222

BG = "#0B1020"
CYAN = "#56D7EC"
PURPLE = "#B697FF"
GOLD = "#FFC76A"
MINT = "#76E1B6"


def word(value, size=22, color=WHITE):
    return Text(value, font="Noto Sans", font_size=size, color=color, weight=BOLD)


def laptop():
    shell = RoundedRectangle(
        width=3.25,
        height=2.25,
        corner_radius=0.16,
        stroke_color="#91C7E0",
        stroke_width=3,
        fill_color="#263B53",
        fill_opacity=1,
    )
    screen = RoundedRectangle(
        width=2.91,
        height=1.88,
        corner_radius=0.08,
        stroke_width=0,
        fill_color="#365572",
        fill_opacity=1,
    )
    sun = Circle(
        radius=0.13, fill_color="#FFE09D", fill_opacity=1, stroke_width=0
    ).shift(LEFT * 0.85 + UP * 0.47)
    hills = Polygon(
        [-1.42, -0.92, 0],
        [-0.72, 0.0, 0],
        [-0.15, -0.55, 0],
        [0.38, -0.04, 0],
        [1.42, -0.92, 0],
        fill_color="#1B2A45",
        fill_opacity=1,
        stroke_width=0,
    )
    base = Polygon(
        [-1.77, -1.14, 0],
        [1.77, -1.14, 0],
        [1.5, -1.45, 0],
        [-1.5, -1.45, 0],
        stroke_color="#91C7E0",
        fill_color="#536B7D",
        fill_opacity=1,
    )
    return VGroup(shell, screen, sun, hills, base)


def cloud(color=PURPLE):
    pieces = VGroup(
        Circle(radius=0.46).shift(LEFT * 0.6 + DOWN * 0.13),
        Circle(radius=0.6).shift(UP * 0.13),
        Circle(radius=0.43).shift(RIGHT * 0.59 + DOWN * 0.13),
        RoundedRectangle(width=1.9, height=0.55, corner_radius=0.22).shift(DOWN * 0.33),
    )
    for shape in pieces:
        shape.set_fill("#393250", opacity=1).set_stroke(color, width=2)
    return pieces


def server():
    shell = RoundedRectangle(
        width=1.6,
        height=2.0,
        corner_radius=0.17,
        stroke_color=PURPLE,
        stroke_width=3,
        fill_color="#302849",
        fill_opacity=1,
    )
    faces = VGroup(
        *[
            RoundedRectangle(
                width=1.22,
                height=0.42,
                corner_radius=0.06,
                stroke_color="#9D85D6",
                stroke_width=1,
                fill_color="#554B77",
                fill_opacity=1,
            ).move_to([0, y, 0])
            for y in [0.6, 0, -0.6]
        ]
    )
    lights = VGroup(
        *[Dot([-0.43, y, 0], radius=0.05, color=MINT) for y in [0.6, 0, -0.6]]
    )
    return VGroup(shell, faces, lights)


class YouTubeDesign(Scene):
    def talk(self, role, clip, animation=None):
        color = GOLD if role == "INTERVIEWER" else MINT
        marker = word(role, 18, color).move_to([0, 4.75, 0])
        self.play(FadeIn(marker), run_time=0.15)
        self.add_sound(clip)
        with wave.open(clip, "rb") as audio:
            duration = audio.getnframes() / audio.getframerate()
        if animation is not None:
            run_time = min(3.5, duration - 0.1)
            self.play(animation, run_time=run_time)
            self.wait(max(0.1, duration - run_time))
        else:
            self.wait(duration)
        self.play(FadeOut(marker), run_time=0.15)

    def stage(self, name):
        heading = word(name, 24, GOLD).move_to([0, 3.85, 0])
        self.play(FadeIn(heading), run_time=0.25)
        return heading

    def construct(self):
        self.camera.background_color = BG
        header = word("SYSTEM DESIGN  /  MOCK INTERVIEW", 16, "#8EA8C1").move_to(
            [0, 6.1, 0]
        )
        title = word("DESIGN A VIDEO PLATFORM", 26).move_to([0, 5.55, 0])
        self.add(header, title)
        self.talk("INTERVIEWER", "yt_q.wav")

        computer = laptop().scale(0.8).move_to([-1.8, 0.65, 0])
        computer_label = word("CREATOR", 17, CYAN).next_to(computer, DOWN, buff=0.15)
        storage = cloud().scale(0.9).move_to([1.9, 0.8, 0])
        storage_label = word("OBJECT STORAGE", 16, PURPLE).next_to(
            storage, DOWN, buff=0.2
        )
        stage1 = self.stage("1  RESUMABLE UPLOAD")
        self.talk(
            "ENGINEER",
            "yt_scope.wav",
            AnimationGroup(
                FadeIn(computer),
                FadeIn(computer_label),
                FadeIn(storage),
                FadeIn(storage_label),
                lag_ratio=0.2,
            ),
        )
        path = CubicBezier(
            [-0.9, -1.2, 0], [-1.0, -2.6, 0], [1.5, -2.8, 0], [1.9, -0.45, 0]
        )
        path_line = DashedVMobject(path, num_dashes=25, color="#688399")
        packets = []
        for index in range(3):
            packet = video_frame(index).scale(0.68).move_to(path.get_start())
            packets.append(
                Succession(FadeIn(packet), MoveAlongPath(packet, path), FadeOut(packet))
            )
        self.add(path_line)
        self.talk("ENGINEER", "yt_upload.wav", Succession(*packets))
        self.play(
            FadeOut(
                VGroup(
                    stage1, computer, computer_label, storage, storage_label, path_line
                )
            ),
            run_time=0.35,
        )

        stage2 = self.stage("2  BACKGROUND PROCESSING")
        original = video_frame(1).scale(1.2).move_to([-2.5, 0.3, 0])
        worker = server().move_to([0, 0.3, 0])
        worker_label = word("WORKER", 16, CYAN).next_to(worker, DOWN, buff=0.2)
        outputs = VGroup(
            *[
                video_frame(i).scale(0.7).move_to([2.25, y, 0])
                for i, y in enumerate([1.25, 0.3, -0.65])
            ]
        )
        resolutions = VGroup(
            *[
                word(s, 15, GOLD).next_to(outputs[i], RIGHT, buff=0.1)
                for i, s in enumerate(["1080p", "720p", "360p"])
            ]
        )
        self.talk(
            "ENGINEER",
            "yt_process.wav",
            AnimationGroup(
                FadeIn(original),
                FadeIn(worker),
                FadeIn(worker_label),
                LaggedStart(
                    *(FadeIn(v, shift=RIGHT * 0.2) for v in outputs), lag_ratio=0.2
                ),
                FadeIn(resolutions),
                lag_ratio=0.2,
            ),
        )
        self.play(
            FadeOut(
                VGroup(stage2, original, worker, worker_label, outputs, resolutions)
            ),
            run_time=0.35,
        )

        stage3 = self.stage("3  PLAYBACK")
        viewer = laptop().scale(0.7).move_to([-2.0, 0.5, 0])
        viewer_label = word("VIEWER", 17, CYAN).next_to(viewer, DOWN, buff=0.1)
        edge = cloud(CYAN).scale(0.82).move_to([1.8, 0.5, 0])
        edge_label = word("CDN CACHE", 16, CYAN).next_to(edge, DOWN, buff=0.18)
        line = Arrow(
            edge.get_left(), viewer.get_right(), buff=0.15, color=CYAN, stroke_width=4
        )
        self.talk(
            "ENGINEER",
            "yt_delivery.wav",
            AnimationGroup(
                FadeIn(viewer),
                FadeIn(viewer_label),
                FadeIn(edge),
                FadeIn(edge_label),
                GrowArrow(line),
                lag_ratio=0.2,
            ),
        )
        quality = word("1080p  →  720p  →  360p", 22, GOLD).move_to([0, -2.35, 0])
        self.talk("ENGINEER", "yt_adaptive.wav", FadeIn(quality))
        self.play(
            FadeOut(
                VGroup(stage3, viewer, viewer_label, edge, edge_label, line, quality)
            ),
            run_time=0.35,
        )

        stage4 = self.stage("4  RELIABILITY")
        retry = word("RETRY FAILED JOBS SAFELY", 20, MINT).move_to([0, 1.3, 0])
        state = word("PROCESSING  →  READY", 23, GOLD).move_to([0, 0.15, 0])
        metrics = word("MONITOR ERRORS + STARTUP", 19, CYAN).move_to([0, -1.0, 0])
        self.talk(
            "ENGINEER",
            "yt_failure.wav",
            LaggedStart(FadeIn(retry), FadeIn(state), FadeIn(metrics), lag_ratio=0.4),
        )
        self.play(FadeOut(VGroup(stage4, retry, state, metrics)), run_time=0.35)
        end = (
            VGroup(
                word("UPLOAD", 30, CYAN),
                word("PROCESS", 30, PURPLE),
                word("PLAY", 30, MINT),
            )
            .arrange(DOWN, buff=0.4)
            .move_to([0, 0.3, 0])
        )
        self.talk("ENGINEER", "yt_end.wav", FadeIn(end))
        self.wait(0.6)
