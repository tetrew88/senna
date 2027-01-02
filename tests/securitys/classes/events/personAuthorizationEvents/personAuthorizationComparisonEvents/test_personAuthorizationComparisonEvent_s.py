"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationComparisonEvent
    target = PersonAuthorizationTarget()
