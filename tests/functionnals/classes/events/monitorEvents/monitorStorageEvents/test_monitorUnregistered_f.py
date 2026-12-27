"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorUnregistered
    target = MonitorTarget()
