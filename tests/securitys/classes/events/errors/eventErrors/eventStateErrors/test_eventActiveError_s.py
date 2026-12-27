"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventActiveError
    target = EventTarget()
