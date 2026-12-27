"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileTagsUpdated
    target = EncryptedLogFileTarget()
