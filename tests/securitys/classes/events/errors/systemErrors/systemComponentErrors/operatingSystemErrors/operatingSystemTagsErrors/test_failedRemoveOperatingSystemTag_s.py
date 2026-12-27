"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedRemoveOperatingSystemTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveOperatingSystemTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveOperatingSystemTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveOperatingSystemTag
    target = OperatingSystemTarget()
