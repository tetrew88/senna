"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorizationTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorizationTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorizationTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorizationTimeToLive
    target = PersonAuthorizationTarget()
