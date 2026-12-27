"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEventState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEventState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEventState
    target = EventTarget()
