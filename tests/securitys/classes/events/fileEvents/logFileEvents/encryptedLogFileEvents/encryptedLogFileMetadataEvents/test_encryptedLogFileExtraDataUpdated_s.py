"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileExtraDataUpdated
    target = EncryptedLogFileTarget()
