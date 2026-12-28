"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedRemoveSecretKeyTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSecretKeyTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSecretKeyTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSecretKeyTag
    target = SecretKeyTarget()
