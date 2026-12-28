"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedResetSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSecretKeyTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSecretKeyTimeToLive
    target = SecretKeyTarget()
