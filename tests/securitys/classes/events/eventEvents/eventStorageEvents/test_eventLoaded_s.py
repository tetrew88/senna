"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventLoaded
    target = EventTarget()
