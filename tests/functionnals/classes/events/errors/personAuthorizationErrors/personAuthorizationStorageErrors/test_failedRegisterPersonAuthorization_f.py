"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedRegisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPersonAuthorization
    target = PersonAuthorizationTarget()
