"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileUnlocked
    target = EncryptedFileTarget()
