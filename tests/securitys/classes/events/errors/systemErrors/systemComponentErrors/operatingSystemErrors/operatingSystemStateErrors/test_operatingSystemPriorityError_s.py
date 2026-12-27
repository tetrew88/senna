"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemPriorityError
    target = OperatingSystemTarget()
