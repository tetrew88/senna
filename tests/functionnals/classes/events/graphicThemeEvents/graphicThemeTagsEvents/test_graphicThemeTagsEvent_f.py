"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTagsEvent
    target = GraphicThemeTarget()
