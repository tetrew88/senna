"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorDisabled
    target = NetworkMonitorTarget()
