"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemActiveError
    target = OperatingSystemTarget()
