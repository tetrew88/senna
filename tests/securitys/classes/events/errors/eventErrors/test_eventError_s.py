"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventError
    target = EventTarget()
