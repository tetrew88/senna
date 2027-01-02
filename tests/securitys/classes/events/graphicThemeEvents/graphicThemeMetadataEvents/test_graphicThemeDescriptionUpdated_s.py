"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeDescriptionUpdated
    target = GraphicThemeTarget()
