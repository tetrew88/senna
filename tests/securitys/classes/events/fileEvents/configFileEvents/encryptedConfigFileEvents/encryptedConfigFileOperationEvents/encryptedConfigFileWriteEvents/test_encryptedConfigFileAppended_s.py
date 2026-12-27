"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAppended
    target = EncryptedConfigFileTarget()
