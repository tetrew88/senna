"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
