"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationDeserialized
    target = PersonAuthorizationTarget()
