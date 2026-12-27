"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileSerialized
    target = LogFileTarget()
