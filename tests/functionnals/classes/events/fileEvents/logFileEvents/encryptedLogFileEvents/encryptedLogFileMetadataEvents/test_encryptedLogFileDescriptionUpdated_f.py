"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileDescriptionUpdated
    target = EncryptedLogFileTarget()
