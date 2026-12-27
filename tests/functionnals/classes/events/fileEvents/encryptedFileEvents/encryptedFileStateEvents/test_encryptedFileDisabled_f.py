"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileDisabled
    target = EncryptedFileTarget()
