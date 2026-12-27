"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileCopied
    target = EncryptedFileTarget()
