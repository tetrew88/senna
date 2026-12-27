"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRoutingError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventRoutingError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventRoutingError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventRoutingError
    target = EventTarget()
