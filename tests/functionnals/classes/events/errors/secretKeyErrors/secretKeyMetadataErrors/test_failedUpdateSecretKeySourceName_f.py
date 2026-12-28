"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeySourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeySourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeySourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeySourceName
    target = SecretKeyTarget()
