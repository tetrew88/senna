"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemLockedError
    target = OperatingSystemTarget()
