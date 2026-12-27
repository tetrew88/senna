"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorDeserialized
    target = MonitorTarget()
