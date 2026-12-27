"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUnlockedError
    target = EventTarget()
