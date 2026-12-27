"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemExpiredError
    target = OperatingSystemTarget()
