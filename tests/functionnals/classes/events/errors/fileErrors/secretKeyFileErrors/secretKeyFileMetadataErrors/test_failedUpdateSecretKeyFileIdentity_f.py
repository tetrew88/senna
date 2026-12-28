"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFileIdentity
    target = SecretKeyFileTarget()
