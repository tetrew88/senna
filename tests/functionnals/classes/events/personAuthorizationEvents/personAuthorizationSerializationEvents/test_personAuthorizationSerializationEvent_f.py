"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationSerializationEvent
    target = PersonAuthorizationTarget()
