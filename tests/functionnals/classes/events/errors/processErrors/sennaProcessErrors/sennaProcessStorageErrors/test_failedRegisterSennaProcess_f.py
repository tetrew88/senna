"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedRegisterSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSennaProcess
    target = SennaProcessTarget()
