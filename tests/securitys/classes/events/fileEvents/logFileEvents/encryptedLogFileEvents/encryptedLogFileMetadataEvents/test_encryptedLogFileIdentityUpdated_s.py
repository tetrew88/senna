"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileIdentityUpdated
    target = EncryptedLogFileTarget()
