"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorStateEvent
    target = ApplicationMonitorTarget()
