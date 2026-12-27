"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRouteNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventRouteNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventRouteNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventRouteNotFound
    target = EventTarget()
