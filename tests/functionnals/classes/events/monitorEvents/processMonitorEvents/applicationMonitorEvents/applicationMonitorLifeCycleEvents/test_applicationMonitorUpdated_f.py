"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorUpdated
    target = ApplicationMonitorTarget()
