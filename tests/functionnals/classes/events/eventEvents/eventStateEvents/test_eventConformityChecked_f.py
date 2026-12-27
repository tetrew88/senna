"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventConformityChecked
    target = EventTarget()
