"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.eventStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventStorageError
    target = EventTarget()
