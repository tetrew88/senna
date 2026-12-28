"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedInspectSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSecretKey
    target = SecretKeyTarget()
