"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorCreated
    target = MonitorTarget()
