"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationAccessEvent
    target = PersonAuthorizationTarget()
