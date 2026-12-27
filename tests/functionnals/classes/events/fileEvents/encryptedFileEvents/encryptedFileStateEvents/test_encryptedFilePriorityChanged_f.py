"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFilePriorityChanged
    target = EncryptedFileTarget()
