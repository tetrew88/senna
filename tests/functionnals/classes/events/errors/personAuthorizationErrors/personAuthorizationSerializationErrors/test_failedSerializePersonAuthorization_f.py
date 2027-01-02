"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationSerializationErrors.failedSerializePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePersonAuthorization
    target = PersonAuthorizationTarget()
