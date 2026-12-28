"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyDescription
    target = SecretKeyTarget()
