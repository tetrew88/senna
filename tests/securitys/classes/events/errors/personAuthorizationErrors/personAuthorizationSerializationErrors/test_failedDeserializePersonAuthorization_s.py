"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedDeserializePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePersonAuthorization
    target = PersonAuthorizationTarget()
