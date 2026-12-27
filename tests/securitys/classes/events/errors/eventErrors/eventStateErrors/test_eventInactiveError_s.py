"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventInactiveError
    target = EventTarget()
