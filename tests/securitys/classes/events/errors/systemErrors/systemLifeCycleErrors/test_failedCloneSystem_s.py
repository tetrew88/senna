"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedCloneSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSystem
    target = SystemTarget()
