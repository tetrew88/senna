"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileDeserialized
    target = JsonLogFileTarget()
