"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedWaitProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWaitProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWaitProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWaitProcess
    target = ProcessTarget()
