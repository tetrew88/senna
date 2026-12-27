"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileRead
    target = EncryptedFileTarget()
