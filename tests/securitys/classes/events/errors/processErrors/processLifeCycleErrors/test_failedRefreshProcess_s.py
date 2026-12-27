"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedRefreshProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshProcess
    target = ProcessTarget()
