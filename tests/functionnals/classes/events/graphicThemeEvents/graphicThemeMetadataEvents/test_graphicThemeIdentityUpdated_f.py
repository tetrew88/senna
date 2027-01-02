"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_graphicThemeIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicThemeIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = GraphicThemeIdentityUpdated
    target = GraphicThemeTarget()
