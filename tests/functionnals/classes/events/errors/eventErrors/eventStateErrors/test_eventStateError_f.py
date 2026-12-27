"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventStateError
    target = EventTarget()
