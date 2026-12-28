"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileNotProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileNotProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileNotProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileNotProtected
    target = SecretKeyFileTarget()
