"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileWriteEvents.encryptedConfigFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileWritten
    target = EncryptedConfigFileTarget()
