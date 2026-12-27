"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTagAdded
    target = EncryptedFileTarget()
