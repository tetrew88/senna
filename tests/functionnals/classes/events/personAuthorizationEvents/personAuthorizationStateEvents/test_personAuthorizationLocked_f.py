"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationLocked
    target = PersonAuthorizationTarget()
