"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventTreatedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTreatedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTreatedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTreatedError
    target = EventTarget()
