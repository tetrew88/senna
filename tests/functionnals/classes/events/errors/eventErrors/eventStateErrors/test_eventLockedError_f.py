"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventLockedError
    target = EventTarget()
