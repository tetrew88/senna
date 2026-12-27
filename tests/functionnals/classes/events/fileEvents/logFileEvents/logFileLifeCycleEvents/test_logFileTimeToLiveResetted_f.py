"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTimeToLiveResetted
    target = LogFileTarget()
