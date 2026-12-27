"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedRefreshSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshSystem
    target = SystemTarget()
