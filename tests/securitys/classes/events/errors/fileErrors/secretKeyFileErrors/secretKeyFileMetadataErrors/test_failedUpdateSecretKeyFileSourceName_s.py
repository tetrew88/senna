"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFileSourceName
    target = SecretKeyFileTarget()
