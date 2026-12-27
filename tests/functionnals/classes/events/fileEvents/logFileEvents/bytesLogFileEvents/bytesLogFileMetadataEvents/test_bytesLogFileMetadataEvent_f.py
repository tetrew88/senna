"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileMetadataEvent
    target = BytesLogFileTarget()
