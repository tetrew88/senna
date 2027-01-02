"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeSourceNameUpdated
    target = GraphicThemeTarget()
