"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationDiffChecked
    target = PersonAuthorizationTarget()
