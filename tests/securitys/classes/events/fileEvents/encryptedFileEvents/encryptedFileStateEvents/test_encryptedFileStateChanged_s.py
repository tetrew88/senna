"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileStateChanged
    target = EncryptedFileTarget()
