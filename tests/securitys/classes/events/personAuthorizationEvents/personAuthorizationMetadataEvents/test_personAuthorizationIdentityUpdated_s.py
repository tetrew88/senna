"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationIdentityUpdated
    target = PersonAuthorizationTarget()
