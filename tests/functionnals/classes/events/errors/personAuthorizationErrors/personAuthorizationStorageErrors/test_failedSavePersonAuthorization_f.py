"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedSavePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePersonAuthorization
    target = PersonAuthorizationTarget()
