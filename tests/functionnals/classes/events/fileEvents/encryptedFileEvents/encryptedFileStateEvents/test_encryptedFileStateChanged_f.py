"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileStateChanged
    target = EncryptedFileTarget()
