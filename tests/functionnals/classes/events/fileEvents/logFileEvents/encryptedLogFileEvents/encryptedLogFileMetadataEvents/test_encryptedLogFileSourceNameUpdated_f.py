"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileSourceNameUpdated
    target = EncryptedLogFileTarget()
