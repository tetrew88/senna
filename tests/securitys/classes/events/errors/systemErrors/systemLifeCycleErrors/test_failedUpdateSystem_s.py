"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystem
    target = SystemTarget()
