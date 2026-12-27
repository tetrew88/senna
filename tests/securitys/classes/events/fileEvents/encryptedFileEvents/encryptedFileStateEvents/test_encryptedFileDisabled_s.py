"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileDisabled
    target = EncryptedFileTarget()
