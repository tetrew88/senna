"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorizationExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorizationExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorizationExtraData
    target = PersonAuthorizationTarget()
