"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTagsEvent
    target = LogFileTarget()
