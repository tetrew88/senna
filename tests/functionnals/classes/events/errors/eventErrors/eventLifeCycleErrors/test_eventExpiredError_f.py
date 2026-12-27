"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventExpiredError
    target = EventTarget()
