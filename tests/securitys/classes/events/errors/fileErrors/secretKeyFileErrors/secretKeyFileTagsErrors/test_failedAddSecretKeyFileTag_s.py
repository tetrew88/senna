"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedAddSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSecretKeyFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSecretKeyFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSecretKeyFileTag
    target = SecretKeyFileTarget()
