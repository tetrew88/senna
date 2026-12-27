"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileLocked
    target = EncryptedFileTarget()
