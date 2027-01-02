"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.failedChangePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonAuthorization
    target = PersonAuthorizationTarget()
