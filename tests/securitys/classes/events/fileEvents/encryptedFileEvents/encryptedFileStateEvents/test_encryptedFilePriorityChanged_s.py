"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFilePriorityChanged
    target = EncryptedFileTarget()
