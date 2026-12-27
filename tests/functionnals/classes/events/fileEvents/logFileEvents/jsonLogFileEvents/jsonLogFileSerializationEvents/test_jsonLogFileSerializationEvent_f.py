"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileSerializationEvent
    target = JsonLogFileTarget()
