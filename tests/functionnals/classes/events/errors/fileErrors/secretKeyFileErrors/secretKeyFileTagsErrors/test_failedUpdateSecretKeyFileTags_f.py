"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedUpdateSecretKeyFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFileTags
    target = SecretKeyFileTarget()
