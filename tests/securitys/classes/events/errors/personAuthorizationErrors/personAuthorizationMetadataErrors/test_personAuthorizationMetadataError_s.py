"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.personAuthorizationMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationMetadataError
    target = PersonAuthorizationTarget()
