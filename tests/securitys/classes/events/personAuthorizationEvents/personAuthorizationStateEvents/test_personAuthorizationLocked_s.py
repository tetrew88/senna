"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationLocked
    target = PersonAuthorizationTarget()
