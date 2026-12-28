"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileCreationDatetime
    target = SecretKeyFileTarget()
