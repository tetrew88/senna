"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventSaved
    target = EventTarget()
