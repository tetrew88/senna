"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationStateChanged
    target = PersonAuthorizationTarget()
