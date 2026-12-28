"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCreateSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSennaProcess
    target = SennaProcessTarget()
