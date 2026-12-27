"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorSerialized
    target = MonitorTarget()
