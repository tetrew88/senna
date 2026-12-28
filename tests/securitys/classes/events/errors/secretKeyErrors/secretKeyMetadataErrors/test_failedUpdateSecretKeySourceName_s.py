"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeySourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeySourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeySourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeySourceName
    target = SecretKeyTarget()
