"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeDeserialized
    target = GraphicThemeTarget()
