"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileLocked
    target = EncryptedFileTarget()
