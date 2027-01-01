"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBusState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBusState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBusState
    target = BusTarget()
