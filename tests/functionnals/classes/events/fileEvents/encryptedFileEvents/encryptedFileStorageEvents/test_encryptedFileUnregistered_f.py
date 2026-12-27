"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileUnregistered
    target = EncryptedFileTarget()
