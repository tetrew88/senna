"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationSerialized
    target = PersonAuthorizationTarget()
