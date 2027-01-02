"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAuthorizationPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAuthorizationPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAuthorizationPriority
    target = PersonAuthorizationTarget()
