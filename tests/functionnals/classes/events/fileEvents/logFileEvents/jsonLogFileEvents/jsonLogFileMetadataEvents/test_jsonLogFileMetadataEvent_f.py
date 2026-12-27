"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileMetadataEvent
    target = JsonLogFileTarget()
