"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedSaveProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProcess
    target = ProcessTarget()
