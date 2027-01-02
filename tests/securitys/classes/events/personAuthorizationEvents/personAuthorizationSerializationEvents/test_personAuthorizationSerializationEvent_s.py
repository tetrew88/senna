"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationSerializationEvent
    target = PersonAuthorizationTarget()
