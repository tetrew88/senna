"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeMetadataErrors.failedUpdateGraphicThemeIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateGraphicThemeIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateGraphicThemeIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateGraphicThemeIdentity
    target = GraphicThemeTarget()
