"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedUnlockProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProcess
    target = ProcessTarget()
