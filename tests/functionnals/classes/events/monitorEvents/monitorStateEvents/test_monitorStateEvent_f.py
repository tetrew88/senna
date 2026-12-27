"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStateEvent
    target = MonitorTarget()
