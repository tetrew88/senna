"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileRegistered
    target = EncryptedFileTarget()
