"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileDeleted
    target = EncryptedFileTarget()
