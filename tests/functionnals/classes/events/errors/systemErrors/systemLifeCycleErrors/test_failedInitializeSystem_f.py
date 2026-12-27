"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedInitializeSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSystem
    target = SystemTarget()
