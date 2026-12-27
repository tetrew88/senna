"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUntreatedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUntreatedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUntreatedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUntreatedError
    target = EventTarget()
