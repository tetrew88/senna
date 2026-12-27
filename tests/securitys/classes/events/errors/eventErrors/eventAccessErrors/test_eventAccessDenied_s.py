"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventAccessDenied
    target = EventTarget()
