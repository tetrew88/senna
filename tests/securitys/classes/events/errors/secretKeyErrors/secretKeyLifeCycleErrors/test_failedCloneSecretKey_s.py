"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCloneSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSecretKey
    target = SecretKeyTarget()
