"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEventPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEventPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEventPriority
    target = EventTarget()
