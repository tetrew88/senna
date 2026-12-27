"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventError
    target = EventTarget()
