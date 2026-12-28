"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedRemoveSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSecretKeyFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSecretKeyFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSecretKeyFileTag
    target = SecretKeyFileTarget()
