"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedCreatePersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePersonAuthorization
    target = PersonAuthorizationTarget()
