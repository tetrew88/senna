"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedRemoveSecretKeyTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSecretKeyTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSecretKeyTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSecretKeyTag
    target = SecretKeyTarget()
