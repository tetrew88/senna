"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTagsEvent
    target = LogFileTarget()
