"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeUnregistered
    target = GraphicThemeTarget()
