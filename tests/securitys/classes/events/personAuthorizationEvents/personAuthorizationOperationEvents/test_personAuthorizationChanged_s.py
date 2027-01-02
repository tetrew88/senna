"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationChanged
    target = PersonAuthorizationTarget()
