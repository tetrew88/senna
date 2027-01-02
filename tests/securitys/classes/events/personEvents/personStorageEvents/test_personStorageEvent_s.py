"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonStorageEvent
    target = PersonTarget()
