"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationComparisonEvent
    target = PersonAuthorizationTarget()
