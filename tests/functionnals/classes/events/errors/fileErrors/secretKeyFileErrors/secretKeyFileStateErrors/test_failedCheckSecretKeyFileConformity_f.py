"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedCheckSecretKeyFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyFileConformity
    target = SecretKeyFileTarget()
