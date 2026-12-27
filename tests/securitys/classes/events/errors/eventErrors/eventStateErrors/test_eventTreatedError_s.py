"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventTreatedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTreatedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTreatedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTreatedError
    target = EventTarget()
