"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeExtraDataUpdated
    target = GraphicThemeTarget()
