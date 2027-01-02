"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeRegistered
    target = GraphicThemeTarget()
