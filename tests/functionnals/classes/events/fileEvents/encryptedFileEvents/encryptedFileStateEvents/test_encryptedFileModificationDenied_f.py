"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileModificationDenied
    target = EncryptedFileTarget()
