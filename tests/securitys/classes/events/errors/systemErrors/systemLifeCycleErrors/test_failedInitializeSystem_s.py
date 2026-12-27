"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedInitializeSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSystem
    target = SystemTarget()
