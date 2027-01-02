"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeTagsEvent
    target = GraphicThemeTarget()
