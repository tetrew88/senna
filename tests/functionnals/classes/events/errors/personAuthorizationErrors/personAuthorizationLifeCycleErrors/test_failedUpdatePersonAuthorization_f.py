"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorization
    target = PersonAuthorizationTarget()
