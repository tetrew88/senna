"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemStateError
    target = OperatingSystemTarget()
