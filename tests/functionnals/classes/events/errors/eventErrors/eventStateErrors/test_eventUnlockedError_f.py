"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUnlockedError
    target = EventTarget()
