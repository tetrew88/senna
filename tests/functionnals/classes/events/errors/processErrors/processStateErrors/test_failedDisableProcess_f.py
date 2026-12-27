"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedDisableProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProcess
    target = ProcessTarget()
