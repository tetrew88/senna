"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTimeToLiveResetted
    target = JsonLogFileTarget()
