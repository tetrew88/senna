"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileLifeCycleEvent
    target = EncryptedFileTarget()
