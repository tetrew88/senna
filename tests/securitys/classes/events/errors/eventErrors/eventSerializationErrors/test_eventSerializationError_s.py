"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.eventSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventSerializationError
    target = EventTarget()
