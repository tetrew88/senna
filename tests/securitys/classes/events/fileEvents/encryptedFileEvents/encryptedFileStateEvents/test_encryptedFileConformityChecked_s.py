"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileConformityChecked
    target = EncryptedFileTarget()
