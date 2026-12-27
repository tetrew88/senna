"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.failedRestartProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRestartProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRestartProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRestartProcess
    target = ProcessTarget()
