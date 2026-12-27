"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedDeserializeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeEvent
    target = EventTarget()
