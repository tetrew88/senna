"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedSerializePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePersonAuthorization
    target = PersonAuthorizationTarget()
