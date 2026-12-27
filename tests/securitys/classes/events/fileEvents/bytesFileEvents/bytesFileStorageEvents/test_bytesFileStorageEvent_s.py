"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileStorageEvent
    target = BytesFileTarget()
