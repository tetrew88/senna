"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.secretKeyFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileWriteError
    target = SecretKeyFileTarget()
