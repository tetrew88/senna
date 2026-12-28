"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFileDescription
    target = SecretKeyFileTarget()
