"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventAccessError
    target = EventTarget()
