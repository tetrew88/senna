"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFilePathUpdated
    target = EncryptedLogFileTarget()
