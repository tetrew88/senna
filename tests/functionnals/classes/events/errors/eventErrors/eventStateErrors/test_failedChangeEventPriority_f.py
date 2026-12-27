"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEventPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEventPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEventPriority
    target = EventTarget()
