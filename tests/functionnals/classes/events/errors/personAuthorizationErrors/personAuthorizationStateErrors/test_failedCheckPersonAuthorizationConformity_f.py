"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedCheckPersonAuthorizationConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAuthorizationConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAuthorizationConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAuthorizationConformity
    target = PersonAuthorizationTarget()
