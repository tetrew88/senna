"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventExpiredError
    target = EventTarget()
