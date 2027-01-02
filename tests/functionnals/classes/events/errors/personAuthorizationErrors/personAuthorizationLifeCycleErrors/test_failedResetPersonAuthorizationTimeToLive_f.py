"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedResetPersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPersonAuthorizationTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
