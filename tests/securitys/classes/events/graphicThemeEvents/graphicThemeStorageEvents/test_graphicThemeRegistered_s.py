"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeRegistered
    target = GraphicThemeTarget()
