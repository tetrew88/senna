"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedLoadSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSecretKey
    target = SecretKeyTarget()
