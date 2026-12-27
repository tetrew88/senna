"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileSerialized
    target = EncryptedFileTarget()
