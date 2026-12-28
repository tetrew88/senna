"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyTimeToLive
    target = SecretKeyTarget()
