"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileStateEvent
    target = EncryptedFileTarget()
