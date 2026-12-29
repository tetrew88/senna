"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTimeToLiveResetted
    target = ModMonitorTarget()
