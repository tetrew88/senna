"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeSerialized
    target = GraphicThemeTarget()
