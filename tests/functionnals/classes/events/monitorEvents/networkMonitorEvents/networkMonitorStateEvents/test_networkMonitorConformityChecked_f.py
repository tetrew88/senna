"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorConformityChecked
    target = NetworkMonitorTarget()
