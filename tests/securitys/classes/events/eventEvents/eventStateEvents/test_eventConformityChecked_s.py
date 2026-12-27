"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventConformityChecked
    target = EventTarget()
