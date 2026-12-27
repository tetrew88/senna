"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileRegistered
    target = EncryptedFileTarget()
