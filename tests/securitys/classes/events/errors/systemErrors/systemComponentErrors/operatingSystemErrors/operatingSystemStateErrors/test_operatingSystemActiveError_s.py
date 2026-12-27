"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemActiveError
    target = OperatingSystemTarget()
