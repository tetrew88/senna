"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileDescriptionUpdated
    target = EncryptedFileTarget()
