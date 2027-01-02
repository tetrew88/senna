"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationEvent
    target = PersonAuthorizationTarget()
