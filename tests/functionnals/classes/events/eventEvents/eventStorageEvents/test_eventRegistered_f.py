"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventRegistered
    target = EventTarget()
