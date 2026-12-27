"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedKillProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedKillProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedKillProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedKillProcess
    target = ProcessTarget()
