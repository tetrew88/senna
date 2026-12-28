"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedAddSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSecretKeyFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSecretKeyFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSecretKeyFileTag
    target = SecretKeyFileTarget()
