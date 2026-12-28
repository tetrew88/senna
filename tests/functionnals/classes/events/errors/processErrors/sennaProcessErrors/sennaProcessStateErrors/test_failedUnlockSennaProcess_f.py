"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedUnlockSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSennaProcess
    target = SennaProcessTarget()
