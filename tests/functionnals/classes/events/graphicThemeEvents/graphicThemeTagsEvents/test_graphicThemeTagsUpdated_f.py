"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeTagsUpdated
    target = GraphicThemeTarget()
