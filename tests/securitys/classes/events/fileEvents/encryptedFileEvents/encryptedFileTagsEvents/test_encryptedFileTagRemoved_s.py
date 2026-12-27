"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTagRemoved
    target = EncryptedFileTarget()
