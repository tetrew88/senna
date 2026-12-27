"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileContentUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileContentUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileContentUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileContentUpdated
    target = EncryptedConfigFileTarget()
