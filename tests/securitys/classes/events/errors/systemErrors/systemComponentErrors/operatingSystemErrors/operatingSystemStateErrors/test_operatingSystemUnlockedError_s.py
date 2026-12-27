"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemUnlockedError
    target = OperatingSystemTarget()
