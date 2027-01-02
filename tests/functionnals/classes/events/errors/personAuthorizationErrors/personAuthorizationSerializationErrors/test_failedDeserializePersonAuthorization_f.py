"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedDeserializePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePersonAuthorization
    target = PersonAuthorizationTarget()
