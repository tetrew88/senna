"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeDescription
    target = ChildModeTarget()
