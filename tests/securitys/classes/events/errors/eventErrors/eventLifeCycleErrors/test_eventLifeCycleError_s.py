"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventLifeCycleError
    target = EventTarget()
