"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTimeToLiveResetted
    target = LogFileTarget()
