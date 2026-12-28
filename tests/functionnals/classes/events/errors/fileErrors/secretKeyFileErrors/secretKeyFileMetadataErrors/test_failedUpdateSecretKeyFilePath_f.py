"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFilePath
    target = SecretKeyFileTarget()
