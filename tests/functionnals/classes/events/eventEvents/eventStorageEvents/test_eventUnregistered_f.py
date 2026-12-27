"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUnregistered
    target = EventTarget()
