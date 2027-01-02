"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeExtraData
    target = ChildModeTarget()
