"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileTagsEvents.bytesLogFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTagsEvent
    target = BytesLogFileTarget()
