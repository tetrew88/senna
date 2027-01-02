"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeMetadataEvent
    target = GraphicThemeTarget()
