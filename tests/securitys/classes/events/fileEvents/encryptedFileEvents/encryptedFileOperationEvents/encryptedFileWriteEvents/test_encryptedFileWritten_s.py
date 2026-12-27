"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileWriteEvents.encryptedFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileWritten
    target = EncryptedFileTarget()
