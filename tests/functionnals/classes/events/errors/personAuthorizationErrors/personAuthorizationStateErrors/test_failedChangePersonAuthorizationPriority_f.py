"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonAuthorizationPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonAuthorizationPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonAuthorizationPriority
    target = PersonAuthorizationTarget()
