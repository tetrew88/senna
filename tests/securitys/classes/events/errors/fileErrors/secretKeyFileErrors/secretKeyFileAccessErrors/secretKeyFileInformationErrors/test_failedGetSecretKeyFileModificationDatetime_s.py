"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileModificationDatetime
    target = SecretKeyFileTarget()
