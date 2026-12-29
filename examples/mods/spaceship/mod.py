"""
    example of mod: the applications look like the control panel of a spaceship

        two classes of senna are replaced:
            GraphicTheme: other colors, fonts and decorations
            ArcPart: graduations around the round gauges
"""

"""extra import"""
import math

"""core imports"""
from classes.graphics.elements.parts.arcPart import ArcPart as SennaArcPart
from classes.graphics.graphicTheme import GraphicTheme as SennaGraphicTheme
from classes.mods.mod import Mod
from classes.tools.qtTools.qtTool import QtTool

# number of graduations around a gauge, and their size in pixels
GRADUATIONS_COUNT = 41
GRADUATION_SIZE = 5

class GraphicTheme(SennaGraphicTheme):
    """
        theme of the spaceship: only the values which are different are written
    """

    @staticmethod
    def get_basic_name():
        return "spaceship"

    @staticmethod
    def get_basic_colors():
        return {
            **SennaGraphicTheme.get_basic_colors(),
            "background": "#030a14",
            "secondBackground": "#06182a",
            "card": "#0a2238",
            "secondCard": "#071829",
            "line": "#1c5b80",
            "text": "#d9f1ff",
            "quietText": "#86b3cc",
            "accent": "#2fd6f7",
            "secondAccent": "#2f8cff",
            "accentText": "#03202b",
            "track": "#143a54",
            "good": "#3ddc97"
        }

    @staticmethod
    def get_basic_fonts():
        return {**SennaGraphicTheme.get_basic_fonts(), "title": ["Consolas", "Menlo", "DejaVu Sans Mono"]}

    @staticmethod
    def get_basic_sizes():
        return {**SennaGraphicTheme.get_basic_sizes(), "radius": 5, "gauge": 7}

    @staticmethod
    def get_basic_options():
        return {**SennaGraphicTheme.get_basic_options(), "shadow": False, "border": True, "corners": True, "upperTitle": True}

class ArcPart(SennaArcPart):
    """
        line of a round gauge, inside a circle of graduations
    """

    def draw_part(self, painter):
        left, top, width, height = self.elementArea
        size = min(width, height)
        center = (left + width / 2, top + height / 2)
        color = self.get_theme_color(self.partColor)
        # scale: the graduations are bigger on a big screen
        graduationSize = self.scale(GRADUATION_SIZE)
        space = graduationSize * 2

        # the graduations go from the bottom left (225 degrees) to the bottom right (-45 degrees)
        for index in range(GRADUATIONS_COUNT):
            percentage = index * 100 / (GRADUATIONS_COUNT - 1)

            if percentage <= self.partPercentage:
                angle = math.radians(225 - 270 * percentage / 100)
                points = [(center[0] + math.cos(angle) * radius, center[1] - math.sin(angle) * radius) for radius in (size / 2 - graduationSize, size / 2)]
                QtTool.draw_line(painter, points, color, self.scale(1.5), self.partOpacity)

        # the line of senna is drawn in the graduations, then the part takes back its place
        area = self.elementArea
        self.elementArea = [left + space, top + space, max(1, width - 2 * space), max(1, height - 2 * space)]
        SennaArcPart.draw_part(self, painter)
        self.elementArea = area

class SpaceshipMod(Mod):
    """
        mod which gives its classes to senna
    """

    def on_enable(self):
        self.register_class(GraphicTheme, replaceClass=True)
        self.register_class(ArcPart, replaceClass=True)
