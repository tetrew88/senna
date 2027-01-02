"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedSavePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePersonAuthorization
    target = PersonAuthorizationTarget()
