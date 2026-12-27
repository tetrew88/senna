"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventHandlerFailed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventHandlerFailed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventHandlerFailed
    target = EventTarget()
