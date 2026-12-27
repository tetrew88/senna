"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileAccessEvents.encryptedFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileAnalyzed
    target = EncryptedFileTarget()
