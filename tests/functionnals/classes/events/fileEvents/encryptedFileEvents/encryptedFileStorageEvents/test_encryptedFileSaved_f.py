"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileSaved
    target = EncryptedFileTarget()
