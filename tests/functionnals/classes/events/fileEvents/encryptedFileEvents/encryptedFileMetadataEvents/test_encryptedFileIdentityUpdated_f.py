"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileIdentityUpdated
    target = EncryptedFileTarget()
