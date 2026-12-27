"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventModificationDenied
    target = EventTarget()
