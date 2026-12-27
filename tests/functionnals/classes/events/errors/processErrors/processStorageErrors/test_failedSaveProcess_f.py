"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedSaveProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProcess
    target = ProcessTarget()
