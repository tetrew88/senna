"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeChecksumVerified
    target = GraphicThemeTarget()
