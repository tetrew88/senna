"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorTimeToLiveUpdated
    target = ApplicationMonitorTarget()
