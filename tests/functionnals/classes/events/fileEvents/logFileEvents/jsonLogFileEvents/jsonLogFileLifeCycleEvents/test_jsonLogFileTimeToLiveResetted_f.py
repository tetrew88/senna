"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTimeToLiveResetted
    target = JsonLogFileTarget()
