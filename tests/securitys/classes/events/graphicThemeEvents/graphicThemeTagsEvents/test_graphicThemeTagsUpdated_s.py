"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeTagsUpdated
    target = GraphicThemeTarget()
