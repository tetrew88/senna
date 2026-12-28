"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.failedUpdateSecretKeyIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyIdentity
    target = SecretKeyTarget()
