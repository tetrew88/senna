"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationModificationDenied
    target = PersonAuthorizationTarget()
