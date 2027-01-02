"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedRegisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPersonAuthorization
    target = PersonAuthorizationTarget()
