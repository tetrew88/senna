"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventPriorityError
    target = EventTarget()
