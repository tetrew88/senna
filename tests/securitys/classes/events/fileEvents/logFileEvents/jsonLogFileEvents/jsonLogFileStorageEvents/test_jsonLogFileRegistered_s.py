"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileRegistered
    target = JsonLogFileTarget()
