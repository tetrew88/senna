"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileDeserialized
    target = JsonLogFileTarget()
