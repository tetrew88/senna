"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedUnregisterProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProcess
    target = ProcessTarget()
