"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileLifeCycleEvent
    target = EncryptedFileTarget()
