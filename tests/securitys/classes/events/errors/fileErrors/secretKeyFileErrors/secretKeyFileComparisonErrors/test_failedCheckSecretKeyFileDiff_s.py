"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileDiff
    target = SecretKeyFileTarget()
