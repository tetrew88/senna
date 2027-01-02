"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorizationTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
