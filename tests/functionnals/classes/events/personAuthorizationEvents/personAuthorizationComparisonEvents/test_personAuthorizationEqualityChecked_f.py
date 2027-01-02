"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationEqualityChecked
    target = PersonAuthorizationTarget()
