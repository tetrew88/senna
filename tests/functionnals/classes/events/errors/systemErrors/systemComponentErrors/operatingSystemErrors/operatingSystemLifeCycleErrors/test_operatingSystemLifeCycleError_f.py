"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemLifeCycleError
    target = OperatingSystemTarget()
