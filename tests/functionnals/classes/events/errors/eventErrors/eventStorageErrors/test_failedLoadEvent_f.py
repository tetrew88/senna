"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedLoadEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadEvent
    target = EventTarget()
