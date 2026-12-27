"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAppended
    target = EncryptedFileTarget()
