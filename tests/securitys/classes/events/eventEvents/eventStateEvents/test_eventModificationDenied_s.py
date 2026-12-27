"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventModificationDenied
    target = EventTarget()
