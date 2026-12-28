"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedLockSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSennaProcess
    target = SennaProcessTarget()
