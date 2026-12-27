"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedResumeProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResumeProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResumeProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResumeProcess
    target = ProcessTarget()
