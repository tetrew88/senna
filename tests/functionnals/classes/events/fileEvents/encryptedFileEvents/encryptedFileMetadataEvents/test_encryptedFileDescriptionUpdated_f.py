"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileDescriptionUpdated
    target = EncryptedFileTarget()
