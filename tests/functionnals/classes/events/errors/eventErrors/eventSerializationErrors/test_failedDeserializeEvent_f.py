"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedDeserializeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeEvent
    target = EventTarget()
