"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorCreated
    target = NetworkMonitorTarget()
