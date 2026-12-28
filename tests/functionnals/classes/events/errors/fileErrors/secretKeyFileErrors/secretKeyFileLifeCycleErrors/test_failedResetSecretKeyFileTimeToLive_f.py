"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedResetSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSecretKeyFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
