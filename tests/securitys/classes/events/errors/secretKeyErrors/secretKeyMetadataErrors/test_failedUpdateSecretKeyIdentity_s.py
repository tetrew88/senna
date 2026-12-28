"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyIdentity
    target = SecretKeyTarget()
