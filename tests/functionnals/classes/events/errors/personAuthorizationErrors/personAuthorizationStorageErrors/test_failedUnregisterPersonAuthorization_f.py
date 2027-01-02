"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedUnregisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterPersonAuthorization
    target = PersonAuthorizationTarget()
