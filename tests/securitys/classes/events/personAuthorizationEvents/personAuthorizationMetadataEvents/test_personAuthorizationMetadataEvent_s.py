"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationMetadataEvent
    target = PersonAuthorizationTarget()
