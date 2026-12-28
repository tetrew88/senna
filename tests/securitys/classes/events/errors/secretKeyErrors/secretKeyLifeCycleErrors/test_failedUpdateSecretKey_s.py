"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKey
    target = SecretKeyTarget()
