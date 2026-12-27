"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileUnregistered
    target = EncryptedFileTarget()
