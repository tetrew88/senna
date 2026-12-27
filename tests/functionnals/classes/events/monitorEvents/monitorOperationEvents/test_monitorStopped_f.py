"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStopped
    target = MonitorTarget()
