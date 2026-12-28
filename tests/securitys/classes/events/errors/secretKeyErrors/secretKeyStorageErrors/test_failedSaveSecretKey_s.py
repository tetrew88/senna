"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedSaveSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSecretKey
    target = SecretKeyTarget()
