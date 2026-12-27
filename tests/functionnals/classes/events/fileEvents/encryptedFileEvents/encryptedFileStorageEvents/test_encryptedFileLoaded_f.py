"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileLoaded
    target = EncryptedFileTarget()
