"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationSerialized
    target = PersonAuthorizationTarget()
