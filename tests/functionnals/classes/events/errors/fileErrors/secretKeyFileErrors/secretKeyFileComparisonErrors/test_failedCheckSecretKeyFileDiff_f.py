"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyFileDiff
    target = SecretKeyFileTarget()
