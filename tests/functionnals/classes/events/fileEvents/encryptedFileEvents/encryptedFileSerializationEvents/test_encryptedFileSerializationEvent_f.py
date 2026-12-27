"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileSerializationEvent
    target = EncryptedFileTarget()
