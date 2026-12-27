"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileLoaded
    target = EncryptedFileTarget()
