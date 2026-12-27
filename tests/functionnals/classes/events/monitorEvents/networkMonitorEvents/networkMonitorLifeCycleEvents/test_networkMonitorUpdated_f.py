"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorUpdated
    target = NetworkMonitorTarget()
