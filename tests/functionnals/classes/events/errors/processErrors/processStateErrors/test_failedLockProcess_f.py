"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedLockProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProcess
    target = ProcessTarget()
