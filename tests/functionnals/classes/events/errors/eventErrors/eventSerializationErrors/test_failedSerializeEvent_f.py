"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedSerializeEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeEvent
    target = EventTarget()
