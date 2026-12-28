"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSecretKeyPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSecretKeyPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSecretKeyPriority
    target = SecretKeyTarget()
