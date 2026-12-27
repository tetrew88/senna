"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventHandlerFailed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventHandlerFailed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventHandlerFailed
    target = EventTarget()
