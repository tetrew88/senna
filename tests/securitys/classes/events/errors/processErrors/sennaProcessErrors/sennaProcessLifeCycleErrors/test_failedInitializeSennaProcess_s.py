"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedInitializeSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSennaProcess
    target = SennaProcessTarget()
