"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.failedLoadSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSennaProcess
    target = SennaProcessTarget()
