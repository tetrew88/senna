"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileConformityChecked
    target = EncryptedFileTarget()
