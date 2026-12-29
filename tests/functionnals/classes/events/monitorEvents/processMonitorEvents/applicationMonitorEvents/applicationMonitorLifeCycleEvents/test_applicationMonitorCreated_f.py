"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorCreated
    target = ApplicationMonitorTarget()
