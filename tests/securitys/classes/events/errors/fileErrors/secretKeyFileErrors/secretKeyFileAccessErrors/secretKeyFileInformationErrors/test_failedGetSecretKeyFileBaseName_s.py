"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileBaseName
    target = SecretKeyFileTarget()
