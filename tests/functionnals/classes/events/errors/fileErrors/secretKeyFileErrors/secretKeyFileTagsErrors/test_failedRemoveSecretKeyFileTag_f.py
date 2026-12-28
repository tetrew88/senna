"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedRemoveSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSecretKeyFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSecretKeyFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSecretKeyFileTag
    target = SecretKeyFileTarget()
