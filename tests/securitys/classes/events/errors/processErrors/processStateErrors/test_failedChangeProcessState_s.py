"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedChangeProcessState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessState
    target = ProcessTarget()
