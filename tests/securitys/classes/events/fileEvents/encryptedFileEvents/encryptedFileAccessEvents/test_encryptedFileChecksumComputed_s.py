"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileChecksumComputed
    target = EncryptedFileTarget()
