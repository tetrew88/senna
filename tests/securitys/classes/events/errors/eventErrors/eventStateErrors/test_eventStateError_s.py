"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventStateError
    target = EventTarget()
