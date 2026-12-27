"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileStorageEvent
    target = BytesConfigFileTarget()
