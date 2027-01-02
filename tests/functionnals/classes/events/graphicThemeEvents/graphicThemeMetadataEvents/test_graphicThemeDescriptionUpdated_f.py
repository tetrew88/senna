"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeDescriptionUpdated
    target = GraphicThemeTarget()
