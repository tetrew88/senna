"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedUnregisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPersonAuthorization
    target = PersonAuthorizationTarget()
