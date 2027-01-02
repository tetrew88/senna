"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationConformityChecked
    target = PersonAuthorizationTarget()
