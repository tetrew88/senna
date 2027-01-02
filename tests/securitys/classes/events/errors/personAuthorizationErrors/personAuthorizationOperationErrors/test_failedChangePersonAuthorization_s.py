"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.failedChangePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAuthorization
    target = PersonAuthorizationTarget()
