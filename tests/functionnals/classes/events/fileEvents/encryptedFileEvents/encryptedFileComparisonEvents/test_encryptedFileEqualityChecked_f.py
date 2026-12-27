"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileComparisonEvents.encryptedFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileEqualityChecked
    target = EncryptedFileTarget()
