"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedDisableProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProcess
    target = ProcessTarget()
