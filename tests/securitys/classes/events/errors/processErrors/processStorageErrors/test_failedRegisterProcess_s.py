"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedRegisterProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProcess
    target = ProcessTarget()
