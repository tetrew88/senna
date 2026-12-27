"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventInactiveError
    target = EventTarget()
