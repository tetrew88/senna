"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedResetSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSecretKeyTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSecretKeyTimeToLive
    target = SecretKeyTarget()
