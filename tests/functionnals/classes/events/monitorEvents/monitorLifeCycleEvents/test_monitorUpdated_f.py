"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorUpdated
    target = MonitorTarget()
