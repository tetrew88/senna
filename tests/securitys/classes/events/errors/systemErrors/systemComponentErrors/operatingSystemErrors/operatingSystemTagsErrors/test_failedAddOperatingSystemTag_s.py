"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedAddOperatingSystemTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddOperatingSystemTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddOperatingSystemTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddOperatingSystemTag
    target = OperatingSystemTarget()
