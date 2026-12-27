"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileCreated
    target = EncryptedFileTarget()
