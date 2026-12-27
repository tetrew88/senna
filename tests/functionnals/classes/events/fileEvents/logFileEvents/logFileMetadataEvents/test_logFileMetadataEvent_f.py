"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileMetadataEvent
    target = LogFileTarget()
