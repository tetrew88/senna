"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTimeToLiveResetted
    target = MonitorTarget()
