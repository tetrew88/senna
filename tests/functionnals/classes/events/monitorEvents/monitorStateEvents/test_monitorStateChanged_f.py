"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStateChanged
    target = MonitorTarget()
