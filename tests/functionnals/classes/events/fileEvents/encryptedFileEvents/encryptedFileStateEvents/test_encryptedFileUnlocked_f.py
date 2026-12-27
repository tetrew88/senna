"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileUnlocked
    target = EncryptedFileTarget()
