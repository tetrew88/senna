"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedCheckOperatingSystemConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckOperatingSystemConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckOperatingSystemConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckOperatingSystemConformity
    target = OperatingSystemTarget()
