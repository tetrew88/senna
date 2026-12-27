"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedCheckOperatingSystemConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckOperatingSystemConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckOperatingSystemConformity
    target = OperatingSystemTarget()
