"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileDeserialized
    target = EncryptedFileTarget()
