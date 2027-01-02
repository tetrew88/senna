"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeSourceName
    target = ChildModeTarget()
