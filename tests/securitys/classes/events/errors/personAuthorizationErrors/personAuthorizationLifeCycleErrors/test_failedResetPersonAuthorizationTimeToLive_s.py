"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedResetPersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPersonAuthorizationTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
