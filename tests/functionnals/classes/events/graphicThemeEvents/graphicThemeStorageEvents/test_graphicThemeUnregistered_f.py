"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeUnregistered
    target = GraphicThemeTarget()
