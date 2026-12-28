"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyExtraData
    target = SecretKeyTarget()
