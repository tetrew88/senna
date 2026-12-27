"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedStopProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProcess
    target = ProcessTarget()
