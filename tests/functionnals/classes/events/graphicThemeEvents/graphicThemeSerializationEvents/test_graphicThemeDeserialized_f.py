"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeDeserialized
    target = GraphicThemeTarget()
