"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemPriorityError
    target = OperatingSystemTarget()
