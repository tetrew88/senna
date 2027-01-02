"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedCheckPersonAuthorizationConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAuthorizationConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAuthorizationConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAuthorizationConformity
    target = PersonAuthorizationTarget()
