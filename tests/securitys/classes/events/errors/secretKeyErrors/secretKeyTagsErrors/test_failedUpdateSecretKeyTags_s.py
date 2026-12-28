"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedUpdateSecretKeyTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyTags
    target = SecretKeyTarget()
