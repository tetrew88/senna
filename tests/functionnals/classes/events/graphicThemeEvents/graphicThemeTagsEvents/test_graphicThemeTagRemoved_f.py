"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTagRemoved
    target = GraphicThemeTarget()
