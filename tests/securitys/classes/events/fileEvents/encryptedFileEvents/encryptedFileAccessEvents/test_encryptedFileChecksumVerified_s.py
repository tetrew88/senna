"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileChecksumVerified
    target = EncryptedFileTarget()
