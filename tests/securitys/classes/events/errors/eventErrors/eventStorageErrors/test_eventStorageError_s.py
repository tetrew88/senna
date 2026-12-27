"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.eventStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventStorageError
    target = EventTarget()
