"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
