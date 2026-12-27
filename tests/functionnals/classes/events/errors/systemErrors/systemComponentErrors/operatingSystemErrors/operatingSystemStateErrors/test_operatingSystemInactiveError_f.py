"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemInactiveError
    target = OperatingSystemTarget()
