"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeExtraDataUpdated
    target = GraphicThemeTarget()
