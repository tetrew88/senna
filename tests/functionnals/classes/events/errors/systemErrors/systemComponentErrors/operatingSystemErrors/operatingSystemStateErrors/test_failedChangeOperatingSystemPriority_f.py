"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeOperatingSystemPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeOperatingSystemPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeOperatingSystemPriority
    target = OperatingSystemTarget()
