"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventLifeCycleErrors.eventLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventLifeCycleError
    target = EventTarget()
