"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemStateError
    target = OperatingSystemTarget()
