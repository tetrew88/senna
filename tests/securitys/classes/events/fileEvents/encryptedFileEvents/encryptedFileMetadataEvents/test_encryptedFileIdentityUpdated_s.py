"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileIdentityUpdated
    target = EncryptedFileTarget()
