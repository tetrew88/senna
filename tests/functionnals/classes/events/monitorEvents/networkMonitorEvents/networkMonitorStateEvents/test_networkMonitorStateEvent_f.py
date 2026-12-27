"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStateEvent
    target = NetworkMonitorTarget()
