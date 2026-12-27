"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileInspected
    target = EncryptedFileTarget()
