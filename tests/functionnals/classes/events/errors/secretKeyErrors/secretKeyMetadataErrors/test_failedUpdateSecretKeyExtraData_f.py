"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyExtraData
    target = SecretKeyTarget()
