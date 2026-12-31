"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerStorageEvent
    target = ElementManagerTarget()