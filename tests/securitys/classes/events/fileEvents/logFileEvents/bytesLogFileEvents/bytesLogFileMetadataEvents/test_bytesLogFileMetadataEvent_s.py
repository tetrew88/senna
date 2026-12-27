"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileMetadataEvent
    target = BytesLogFileTarget()
