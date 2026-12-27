"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTimeToLiveUpdated
    target = JsonLogFileTarget()
