"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.eventSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventSerializationError
    target = EventTarget()
