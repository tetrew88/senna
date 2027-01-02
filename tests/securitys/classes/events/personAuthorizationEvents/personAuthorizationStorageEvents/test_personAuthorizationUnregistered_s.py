"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationUnregistered
    target = PersonAuthorizationTarget()
