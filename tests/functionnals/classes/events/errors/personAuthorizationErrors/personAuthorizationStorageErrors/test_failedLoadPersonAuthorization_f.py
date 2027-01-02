"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedLoadPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPersonAuthorization
    target = PersonAuthorizationTarget()
