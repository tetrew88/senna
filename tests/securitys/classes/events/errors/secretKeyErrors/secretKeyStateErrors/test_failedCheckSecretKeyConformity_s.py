"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedCheckSecretKeyConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyConformity
    target = SecretKeyTarget()
