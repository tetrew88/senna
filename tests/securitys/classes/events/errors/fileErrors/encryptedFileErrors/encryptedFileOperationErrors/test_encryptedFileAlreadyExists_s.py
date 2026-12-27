"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAlreadyExists
    target = EncryptedFileTarget()
