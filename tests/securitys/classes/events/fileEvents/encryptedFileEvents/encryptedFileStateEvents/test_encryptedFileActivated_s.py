"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileActivated
    target = EncryptedFileTarget()
