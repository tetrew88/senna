"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorModificationDenied
    target = NetworkMonitorTarget()
