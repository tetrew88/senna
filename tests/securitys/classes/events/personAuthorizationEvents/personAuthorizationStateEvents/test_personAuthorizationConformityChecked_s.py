"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationConformityChecked
    target = PersonAuthorizationTarget()
