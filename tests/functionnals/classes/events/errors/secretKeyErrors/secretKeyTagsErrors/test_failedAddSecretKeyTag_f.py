"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedAddSecretKeyTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSecretKeyTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSecretKeyTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSecretKeyTag
    target = SecretKeyTarget()
