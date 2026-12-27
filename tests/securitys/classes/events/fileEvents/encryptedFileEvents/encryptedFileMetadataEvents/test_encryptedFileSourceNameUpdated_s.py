"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileSourceNameUpdated
    target = EncryptedFileTarget()
