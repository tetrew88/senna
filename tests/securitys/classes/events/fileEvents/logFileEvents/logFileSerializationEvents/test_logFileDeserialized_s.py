"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileDeserialized
    target = LogFileTarget()
