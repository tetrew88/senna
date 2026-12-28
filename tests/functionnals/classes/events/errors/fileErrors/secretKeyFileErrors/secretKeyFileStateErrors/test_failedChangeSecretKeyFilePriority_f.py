"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSecretKeyFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSecretKeyFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSecretKeyFilePriority
    target = SecretKeyFileTarget()
