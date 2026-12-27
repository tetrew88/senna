"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileDescriptionUpdated
    target = EncryptedLogFileTarget()
