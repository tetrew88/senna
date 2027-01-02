"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeDescription
    target = ChildModeTarget()
