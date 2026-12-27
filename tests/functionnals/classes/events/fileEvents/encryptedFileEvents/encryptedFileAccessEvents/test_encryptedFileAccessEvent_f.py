"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileAccessEvent
    target = EncryptedFileTarget()
