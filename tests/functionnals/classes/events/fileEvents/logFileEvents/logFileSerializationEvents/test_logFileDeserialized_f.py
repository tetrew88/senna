"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileDeserialized
    target = LogFileTarget()
