"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemError
    target = OperatingSystemTarget()
