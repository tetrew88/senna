"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileLifeCycleEvent
    target = JsonLogFileTarget()
