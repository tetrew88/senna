"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileSerialized
    target = EncryptedFileTarget()
