"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTagsUpdated
    target = EncryptedFileTarget()
