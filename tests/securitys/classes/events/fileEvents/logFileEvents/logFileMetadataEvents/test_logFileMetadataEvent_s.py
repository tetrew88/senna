"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileMetadataEvent
    target = LogFileTarget()
