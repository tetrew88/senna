"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeIdentityUpdated
    target = GraphicThemeTarget()
