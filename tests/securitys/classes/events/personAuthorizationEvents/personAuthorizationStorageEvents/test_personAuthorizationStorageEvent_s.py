"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationStorageEvent
    target = PersonAuthorizationTarget()
