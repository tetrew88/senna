"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTagAdded
    target = GraphicThemeTarget()
