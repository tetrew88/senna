"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUntreatedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUntreatedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUntreatedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUntreatedError
    target = EventTarget()
