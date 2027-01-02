"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationPriorityChanged
    target = PersonAuthorizationTarget()
