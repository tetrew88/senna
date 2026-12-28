"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedInitializeSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSecretKey
    target = SecretKeyTarget()
