"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTimeToLiveUpdated
    target = EncryptedFileTarget()
