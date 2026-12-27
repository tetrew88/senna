"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFilePathUpdated
    target = EncryptedFileTarget()
