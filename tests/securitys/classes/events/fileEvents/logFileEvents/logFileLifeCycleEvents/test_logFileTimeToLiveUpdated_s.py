"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTimeToLiveUpdated
    target = LogFileTarget()
