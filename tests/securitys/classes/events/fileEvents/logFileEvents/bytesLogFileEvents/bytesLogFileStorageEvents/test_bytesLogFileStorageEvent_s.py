"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileStorageEvent
    target = BytesLogFileTarget()
