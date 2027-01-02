"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStateEvents.graphicThemeModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeModificationDenied
    target = GraphicThemeTarget()
