"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRouteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRouteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRouteEvent
    target = EventTarget()
