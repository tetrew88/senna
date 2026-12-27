"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedSuspendProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSuspendProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSuspendProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSuspendProcess
    target = ProcessTarget()
