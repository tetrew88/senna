"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeMetadataEvent
    target = GraphicThemeTarget()
