"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationDisabled
    target = PersonAuthorizationTarget()
