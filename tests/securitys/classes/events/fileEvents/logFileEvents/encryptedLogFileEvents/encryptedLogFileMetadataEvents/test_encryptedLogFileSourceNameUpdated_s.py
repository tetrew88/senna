"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileSourceNameUpdated
    target = EncryptedLogFileTarget()
