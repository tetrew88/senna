"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedResetSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSecretKeyFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
