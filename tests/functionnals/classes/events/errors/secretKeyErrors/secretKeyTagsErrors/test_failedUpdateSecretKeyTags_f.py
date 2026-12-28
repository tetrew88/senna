"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedUpdateSecretKeyTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyTags
    target = SecretKeyTarget()
