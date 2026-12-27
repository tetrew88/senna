"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileTimeToLiveResetted
    target = EncryptedFileTarget()
