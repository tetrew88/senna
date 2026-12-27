"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorLoaded
    target = MonitorTarget()
