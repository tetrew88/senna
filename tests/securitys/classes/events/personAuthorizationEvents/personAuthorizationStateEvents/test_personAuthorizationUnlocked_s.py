"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationUnlocked
    target = PersonAuthorizationTarget()
