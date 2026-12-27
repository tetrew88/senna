"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileRenamed
    target = EncryptedFileTarget()
