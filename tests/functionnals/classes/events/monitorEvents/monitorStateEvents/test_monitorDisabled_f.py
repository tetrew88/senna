"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorDisabled
    target = MonitorTarget()
