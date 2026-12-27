"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileExtraDataUpdated
    target = EncryptedFileTarget()
