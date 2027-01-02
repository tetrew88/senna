"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_graphicThemeModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = GraphicThemeModificationDenied
    target = GraphicThemeTarget()
