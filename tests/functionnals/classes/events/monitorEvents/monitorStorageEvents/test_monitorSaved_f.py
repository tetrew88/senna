"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorSaved
    target = MonitorTarget()
