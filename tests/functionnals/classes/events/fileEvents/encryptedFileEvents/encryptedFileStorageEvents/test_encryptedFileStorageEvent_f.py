"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileStorageEvent
    target = EncryptedFileTarget()
