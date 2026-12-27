"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedLoadProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProcess
    target = ProcessTarget()
