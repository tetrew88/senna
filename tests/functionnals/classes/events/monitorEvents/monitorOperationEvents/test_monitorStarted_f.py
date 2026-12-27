"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorOperationEvents.monitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStarted
    target = MonitorTarget()
