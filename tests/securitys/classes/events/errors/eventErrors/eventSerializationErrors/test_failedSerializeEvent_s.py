"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedSerializeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeEvent
    target = EventTarget()
