"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileModificationDenied
    target = EncryptedFileTarget()
