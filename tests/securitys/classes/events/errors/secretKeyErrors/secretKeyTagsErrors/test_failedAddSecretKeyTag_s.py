"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedAddSecretKeyTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSecretKeyTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSecretKeyTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSecretKeyTag
    target = SecretKeyTarget()
