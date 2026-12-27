"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAlreadyExists
    target = EncryptedConfigFileTarget()
