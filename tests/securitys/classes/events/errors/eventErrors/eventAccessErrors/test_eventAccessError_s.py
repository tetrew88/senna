"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventAccessError
    target = EventTarget()
