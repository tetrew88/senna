"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.invalidSecretKeyFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSecretKeyFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSecretKeyFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSecretKeyFileData
    target = SecretKeyFileTarget()
