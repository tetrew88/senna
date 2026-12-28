"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedCheckSecretKeyFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileConformity
    target = SecretKeyFileTarget()
