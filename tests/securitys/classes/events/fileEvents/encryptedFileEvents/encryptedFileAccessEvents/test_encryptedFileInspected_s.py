"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileInspected
    target = EncryptedFileTarget()
