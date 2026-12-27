"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileMoved
    target = EncryptedFileTarget()
