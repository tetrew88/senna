"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorActivated
    target = NetworkMonitorTarget()
