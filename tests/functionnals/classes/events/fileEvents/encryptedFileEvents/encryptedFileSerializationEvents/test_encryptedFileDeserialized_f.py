"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileDeserialized
    target = EncryptedFileTarget()
