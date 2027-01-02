"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationComparisonEvents.personAuthorizationDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationDiffChecked
    target = PersonAuthorizationTarget()
