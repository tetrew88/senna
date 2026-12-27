"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileEvent
    target = EncryptedFileTarget()
