"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileIdentityUpdated
    target = EncryptedLogFileTarget()
