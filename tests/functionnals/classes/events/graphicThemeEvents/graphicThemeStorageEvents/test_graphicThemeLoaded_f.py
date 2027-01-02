"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeLoaded
    target = GraphicThemeTarget()
