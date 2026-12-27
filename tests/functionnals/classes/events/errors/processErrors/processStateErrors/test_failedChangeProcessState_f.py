"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessState
    target = ProcessTarget()
