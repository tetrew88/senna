"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemLifeCycleError
    target = OperatingSystemTarget()
