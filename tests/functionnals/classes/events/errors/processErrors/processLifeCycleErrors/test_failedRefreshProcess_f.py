"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedRefreshProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshProcess
    target = ProcessTarget()
