"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileEqualityChecked
    target = EncryptedFileTarget()
