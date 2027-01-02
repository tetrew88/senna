"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationActivated
    target = PersonAuthorizationTarget()
