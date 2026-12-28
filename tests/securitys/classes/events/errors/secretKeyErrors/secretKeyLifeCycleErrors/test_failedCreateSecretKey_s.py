"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCreateSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSecretKey
    target = SecretKeyTarget()
