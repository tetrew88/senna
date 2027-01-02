"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeSourceNameUpdated
    target = GraphicThemeTarget()
