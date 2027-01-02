"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedInspectPersonAuthorization import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPersonAuthorization_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPersonAuthorization

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPersonAuthorization
    target = PersonAuthorizationTarget()
