"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyTimeToLive
    target = SecretKeyTarget()
