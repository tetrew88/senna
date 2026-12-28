"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileAccessDatetime
    target = SecretKeyFileTarget()
