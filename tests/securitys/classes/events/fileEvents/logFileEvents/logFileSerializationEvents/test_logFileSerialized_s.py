"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileSerialized
    target = LogFileTarget()
