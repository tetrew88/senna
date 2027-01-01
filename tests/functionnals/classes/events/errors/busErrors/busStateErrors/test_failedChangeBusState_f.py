"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBusState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBusState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBusState
    target = BusTarget()
