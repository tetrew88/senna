"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventActiveError
    target = EventTarget()
