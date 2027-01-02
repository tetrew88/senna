"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedInspectPersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPersonAuthorization
    target = PersonAuthorizationTarget()
