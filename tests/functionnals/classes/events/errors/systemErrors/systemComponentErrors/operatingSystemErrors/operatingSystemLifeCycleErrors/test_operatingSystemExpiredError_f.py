"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemExpiredError
    target = OperatingSystemTarget()
