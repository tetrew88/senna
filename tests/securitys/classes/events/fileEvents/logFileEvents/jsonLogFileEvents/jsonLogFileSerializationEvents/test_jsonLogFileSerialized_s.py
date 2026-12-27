"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileSerialized
    target = JsonLogFileTarget()
