"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileExtraDataUpdated
    target = EncryptedLogFileTarget()
