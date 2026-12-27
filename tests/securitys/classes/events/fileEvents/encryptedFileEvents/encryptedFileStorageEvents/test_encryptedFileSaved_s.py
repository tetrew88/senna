"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileSaved
    target = EncryptedFileTarget()
