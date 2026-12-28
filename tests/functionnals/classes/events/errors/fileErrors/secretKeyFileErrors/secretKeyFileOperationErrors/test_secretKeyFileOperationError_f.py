"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileOperationError
    target = SecretKeyFileTarget()
