"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileActivated
    target = EncryptedFileTarget()
