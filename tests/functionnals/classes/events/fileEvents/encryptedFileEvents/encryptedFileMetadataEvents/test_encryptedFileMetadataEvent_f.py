"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileMetadataEvent
    target = EncryptedFileTarget()
