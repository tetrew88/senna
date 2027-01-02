"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorizationIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorizationIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorizationIdentity
    target = PersonAuthorizationTarget()
