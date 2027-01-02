"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeExtraData
    target = ChildModeTarget()
