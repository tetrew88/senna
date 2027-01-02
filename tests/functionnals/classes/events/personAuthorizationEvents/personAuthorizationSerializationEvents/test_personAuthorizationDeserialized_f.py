"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationDeserialized
    target = PersonAuthorizationTarget()
