"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemInactiveError
    target = OperatingSystemTarget()
