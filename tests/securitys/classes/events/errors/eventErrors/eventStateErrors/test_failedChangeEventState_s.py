"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEventState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEventState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEventState
    target = EventTarget()
