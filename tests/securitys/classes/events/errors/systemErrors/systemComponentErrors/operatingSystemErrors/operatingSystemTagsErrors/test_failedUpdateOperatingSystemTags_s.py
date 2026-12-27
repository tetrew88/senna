"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedUpdateOperatingSystemTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateOperatingSystemTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystemTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateOperatingSystemTags
    target = OperatingSystemTarget()
