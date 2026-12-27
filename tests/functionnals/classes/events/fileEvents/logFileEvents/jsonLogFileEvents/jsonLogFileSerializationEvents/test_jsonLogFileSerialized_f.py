"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileSerialized
    target = JsonLogFileTarget()
