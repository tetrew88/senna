"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRouteNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventRouteNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventRouteNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventRouteNotFound
    target = EventTarget()
