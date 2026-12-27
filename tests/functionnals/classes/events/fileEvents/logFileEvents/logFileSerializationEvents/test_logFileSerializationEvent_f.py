"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileSerializationEvent
    target = LogFileTarget()
