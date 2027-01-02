"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationExtraDataUpdated
    target = PersonAuthorizationTarget()
