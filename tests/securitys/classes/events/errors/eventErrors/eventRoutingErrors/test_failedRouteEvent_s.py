"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRouteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRouteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRouteEvent
    target = EventTarget()
