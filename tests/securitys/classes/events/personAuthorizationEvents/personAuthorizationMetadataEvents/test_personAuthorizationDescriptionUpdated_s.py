"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationDescriptionUpdated
    target = PersonAuthorizationTarget()
