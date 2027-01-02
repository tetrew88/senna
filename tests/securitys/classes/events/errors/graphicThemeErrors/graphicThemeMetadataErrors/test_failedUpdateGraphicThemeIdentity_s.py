"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateGraphicThemeIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateGraphicThemeIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateGraphicThemeIdentity
    target = GraphicThemeTarget()
