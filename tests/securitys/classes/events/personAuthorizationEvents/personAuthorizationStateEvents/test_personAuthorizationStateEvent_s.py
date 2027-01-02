"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationStateEvent
    target = PersonAuthorizationTarget()
