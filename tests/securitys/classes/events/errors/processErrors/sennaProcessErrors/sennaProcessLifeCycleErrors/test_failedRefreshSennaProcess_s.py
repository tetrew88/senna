"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedRefreshSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshSennaProcess
    target = SennaProcessTarget()
