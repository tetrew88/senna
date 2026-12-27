"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedUpdateOperatingSystemTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateOperatingSystemTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateOperatingSystemTags
    target = OperatingSystemTarget()
