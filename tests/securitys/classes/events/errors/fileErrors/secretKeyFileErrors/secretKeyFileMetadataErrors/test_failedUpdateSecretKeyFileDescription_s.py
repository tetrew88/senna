"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFileDescription
    target = SecretKeyFileTarget()
