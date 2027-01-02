"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationChecksumVerified
    target = PersonAuthorizationTarget()
