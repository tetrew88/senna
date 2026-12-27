"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStateChanged
    target = NetworkMonitorTarget()
