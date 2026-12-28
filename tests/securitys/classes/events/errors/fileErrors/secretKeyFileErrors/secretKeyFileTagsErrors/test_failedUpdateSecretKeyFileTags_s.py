"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedUpdateSecretKeyFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFileTags
    target = SecretKeyFileTarget()
