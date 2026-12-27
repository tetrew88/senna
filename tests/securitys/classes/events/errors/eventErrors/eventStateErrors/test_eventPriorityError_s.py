"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventPriorityError
    target = EventTarget()
