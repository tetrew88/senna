"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessStorageEvent
    target = PersonAccessTarget()
