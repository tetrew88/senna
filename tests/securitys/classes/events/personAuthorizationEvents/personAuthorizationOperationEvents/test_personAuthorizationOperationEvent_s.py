"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationOperationEvent
    target = PersonAuthorizationTarget()
