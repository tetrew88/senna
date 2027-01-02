"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeSerialized
    target = GraphicThemeTarget()
