"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFileExtraData
    target = SecretKeyFileTarget()
