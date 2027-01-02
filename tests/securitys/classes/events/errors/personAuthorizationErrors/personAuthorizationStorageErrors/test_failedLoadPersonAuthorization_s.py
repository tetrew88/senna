"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedLoadPersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPersonAuthorization
    target = PersonAuthorizationTarget()
