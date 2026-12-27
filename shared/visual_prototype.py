from manim import *

config.pixel_width = 720
config.pixel_height = 1280
config.frame_width = 8
config.frame_height = 14.222

BG = "#0B1020"
CYAN = "#56D7EC"
LAVENDER = "#AF8AFF"
GOLD = "#FFC76A"


def label(text, size, color=WHITE):
    return Text(text, font="Noto Sans", font_size=size, color=color, weight=BOLD)


def video_frame(index):
    sky_colors = ["#41668F", "#765A8A", "#A05E74", "#CF816D", "#DDA06B"]
    bg = RoundedRectangle(
        width=0.82,
        height=0.65,
        corner_radius=0.07,
        fill_color=sky_colors[index % len(sky_colors)],
        fill_opacity=1,
        stroke_color="#E7EDF5",
        stroke_width=1.3,
    )
    sun = Circle(
        radius=0.055, stroke_width=0, fill_color="#FFE2A4", fill_opacity=1
    ).shift(LEFT * 0.21 + UP * 0.16)
    hills = Polygon(
        [-0.39, -0.27, 0],
        [-0.18, 0.0, 0],
        [-0.04, -0.12, 0],
        [0.1, 0.08, 0],
        [0.4, -0.27, 0],
        stroke_width=0,
        fill_color="#202C48",
        fill_opacity=0.85,
    )
    return VGroup(bg, sun, hills)


class UploadVisualPrototype(Scene):
    def construct(self):
        self.camera.background_color = BG
        dot_field = VGroup(
            *[
                Dot([x, y, 0], radius=0.014, color="#34415B")
                for x in [-3.3, -2.4, -1.5, -0.6, 0.3, 1.2, 2.1, 3.0]
                for y in [-4.6, -3.6, -2.6, -1.6, -0.6, 0.4, 1.4, 2.4, 3.4]
            ]
        )
        self.add(dot_field)
        eyebrow = label("A VIDEO'S JOURNEY", 20, CYAN).move_to([0, 5.65, 0])
        title = label("UPLOAD IN PROGRESS", 31).next_to(eyebrow, DOWN, buff=0.23)
        self.play(
            FadeIn(eyebrow, shift=UP * 0.1), FadeIn(title, shift=UP * 0.1), run_time=0.6
        )

        # Laptop: shell, bezel, video still and keyboard base.
        display = RoundedRectangle(
            width=3.8,
            height=2.6,
            corner_radius=0.18,
            stroke_color="#9BCBE2",
            stroke_width=3,
            fill_color="#283E55",
            fill_opacity=1,
        ).move_to([-1.2, 2.0, 0])
        inner = RoundedRectangle(
            width=3.42,
            height=2.18,
            corner_radius=0.1,
            stroke_width=0,
            fill_color="#151C35",
            fill_opacity=1,
        ).move_to(display)
        backdrop = Rectangle(
            width=3.18,
            height=1.91,
            stroke_width=0,
            fill_color="#526A88",
            fill_opacity=1,
        ).move_to(display)
        sun = Circle(
            radius=0.18, fill_color="#FFE09D", fill_opacity=1, stroke_width=0
        ).move_to([-2.1, 2.45, 0])
        ridge_back = Polygon(
            [-2.76, 1.08, 0],
            [-1.9, 2.05, 0],
            [-1.25, 1.46, 0],
            [-0.75, 1.95, 0],
            [0.37, 1.08, 0],
            fill_color="#30445F",
            fill_opacity=1,
            stroke_width=0,
        )
        ridge_front = Polygon(
            [-2.76, 1.08, 0],
            [-1.93, 1.64, 0],
            [-1.4, 1.22, 0],
            [-0.55, 1.74, 0],
            [0.37, 1.08, 0],
            fill_color="#1C2B44",
            fill_opacity=1,
            stroke_width=0,
        )
        base = Polygon(
            [-3.25, 0.64, 0],
            [0.85, 0.64, 0],
            [0.5, 0.27, 0],
            [-2.9, 0.27, 0],
            stroke_color="#9BCBE2",
            stroke_width=2,
            fill_color="#536B7D",
            fill_opacity=1,
        )
        trackpad = Line(
            [-1.6, 0.45, 0], [-0.8, 0.45, 0], color="#263849", stroke_width=4
        )
        laptop = VGroup(
            display, inner, backdrop, sun, ridge_back, ridge_front, base, trackpad
        )
        self.play(FadeIn(laptop, shift=UP * 0.2), run_time=0.8)

        # A stack of video frames leaves the laptop and resolves into a film strip.
        frames = (
            VGroup(*[video_frame(i) for i in range(5)])
            .arrange(RIGHT, buff=0.09)
            .move_to([0, -1.05, 0])
        )
        strip = RoundedRectangle(
            width=5.0,
            height=1.0,
            corner_radius=0.16,
            fill_color="#182941",
            fill_opacity=1,
            stroke_color="#45637E",
            stroke_width=1.5,
        ).move_to(frames)
        film_label = label("VIDEO FILE", 19, "#BDD7E8").next_to(strip, UP, buff=0.18)
        self.play(
            GrowFromCenter(strip),
            FadeIn(film_label),
            LaggedStart(
                *(FadeIn(f, shift=RIGHT * 0.25) for f in frames), lag_ratio=0.12
            ),
            run_time=1.4,
        )

        # Illustrated server with status lights and horizontal rack faces.
        server_shell = RoundedRectangle(
            width=1.62,
            height=2.15,
            corner_radius=0.18,
            stroke_color="#B89AFF",
            stroke_width=3,
            fill_color="#342D55",
            fill_opacity=1,
        ).move_to([2.5, -3.5, 0])
        faces = VGroup(
            *[
                RoundedRectangle(
                    width=1.24,
                    height=0.46,
                    corner_radius=0.08,
                    fill_color="#554B77",
                    fill_opacity=1,
                    stroke_color="#9D85D6",
                    stroke_width=1,
                ).move_to([2.5, y, 0])
                for y in [-2.82, -3.5, -4.18]
            ]
        )
        lights = VGroup(
            *[
                Dot([2.07, y, 0], radius=0.055, color="#75F1B6")
                for y in [-2.82, -3.5, -4.18]
            ]
        )
        slots = VGroup(
            *[
                Line([2.3, y, 0], [2.98, y, 0], color="#9D85D6", stroke_width=2)
                for y in [-2.82, -3.5, -4.18]
            ]
        )
        server = VGroup(server_shell, faces, lights, slots)
        server_text = label("SERVER", 18, "#D6C4FF").next_to(server, DOWN, buff=0.18)
        path = CubicBezier(
            [-2.25, -1.75, 0], [-2.8, -3.4, 0], [0.35, -4.55, 0], [1.6, -3.5, 0]
        )
        dotted_path = DashedVMobject(path, num_dashes=30, color="#46657D")
        self.play(
            FadeIn(server, shift=UP * 0.2),
            FadeIn(server_text),
            Create(dotted_path),
            run_time=0.8,
        )

        marker = label("SENDING VIDEO PARTS", 20, GOLD).move_to([-0.2, -5.4, 0])
        self.play(FadeIn(marker), run_time=0.3)
        for index in range(3):
            packet = video_frame(index).scale(0.75).move_to(path.get_start())
            self.add(packet)
            self.play(
                MoveAlongPath(packet, path),
                Flash(server.get_center(), color=CYAN, flash_radius=0.6),
                run_time=1.05,
            )
            self.remove(packet)
        self.wait(0.5)
        lost = label("CONNECTION LOST", 23, "#FF8D80").move_to(marker)
        failure_cross = Cross(
            Line([-0.9, -3.65, 0], [0.0, -3.65, 0]),
            stroke_color="#FF8D80",
            stroke_width=6,
        )
        self.play(
            ReplacementTransform(marker, lost),
            Create(failure_cross),
            lights.animate.set_color("#FF8D80"),
            run_time=0.5,
        )
        self.wait(1.0)
