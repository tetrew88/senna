"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationLoaded
    target = PersonAuthorizationTarget()
