"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemUnlockedError
    target = OperatingSystemTarget()
