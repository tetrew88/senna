"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationEqualityChecked
    target = PersonAuthorizationTarget()
