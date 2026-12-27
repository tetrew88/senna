"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileStorageEvent
    target = JsonLogFileTarget()
