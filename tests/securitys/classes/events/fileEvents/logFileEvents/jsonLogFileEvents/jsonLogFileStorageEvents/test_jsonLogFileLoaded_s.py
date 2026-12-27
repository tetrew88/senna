"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileLoaded
    target = JsonLogFileTarget()
