"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTimeToLiveUpdated
    target = JsonLogFileTarget()
