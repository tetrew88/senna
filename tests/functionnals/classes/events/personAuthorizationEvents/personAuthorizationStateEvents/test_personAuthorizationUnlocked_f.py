"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationUnlocked
    target = PersonAuthorizationTarget()
