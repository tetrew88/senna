"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemLockedError
    target = OperatingSystemTarget()
