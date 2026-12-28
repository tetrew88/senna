"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedUnregisterSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSennaProcess
    target = SennaProcessTarget()
