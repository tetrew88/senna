"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRoutingError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventRoutingError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventRoutingError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventRoutingError
    target = EventTarget()
