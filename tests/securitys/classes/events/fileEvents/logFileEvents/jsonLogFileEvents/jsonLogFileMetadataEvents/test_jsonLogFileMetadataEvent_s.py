"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileMetadataEvent
    target = JsonLogFileTarget()
