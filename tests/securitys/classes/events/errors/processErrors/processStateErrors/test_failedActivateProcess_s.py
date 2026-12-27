"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedActivateProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProcess
    target = ProcessTarget()
