"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeChecksumVerified
    target = GraphicThemeTarget()
