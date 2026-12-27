"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileChecksumVerified
    target = EncryptedFileTarget()
