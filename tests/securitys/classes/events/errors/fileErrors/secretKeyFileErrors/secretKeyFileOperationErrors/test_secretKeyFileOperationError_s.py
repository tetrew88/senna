"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileOperationError
    target = SecretKeyFileTarget()
