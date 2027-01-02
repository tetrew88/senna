"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.personAuthorizationMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationMetadataError
    target = PersonAuthorizationTarget()
