"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyDescription
    target = SecretKeyTarget()
