"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationStorageEvent
    target = PersonAuthorizationTarget()
