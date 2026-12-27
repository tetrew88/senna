"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedRegisterProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProcess
    target = ProcessTarget()
