"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileUnregistered
    target = JsonLogFileTarget()
