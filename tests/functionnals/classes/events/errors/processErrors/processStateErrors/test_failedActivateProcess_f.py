"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedActivateProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProcess
    target = ProcessTarget()
