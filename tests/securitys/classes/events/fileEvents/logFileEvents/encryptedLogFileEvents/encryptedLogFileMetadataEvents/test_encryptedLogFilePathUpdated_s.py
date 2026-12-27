"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFilePathUpdated
    target = EncryptedLogFileTarget()
