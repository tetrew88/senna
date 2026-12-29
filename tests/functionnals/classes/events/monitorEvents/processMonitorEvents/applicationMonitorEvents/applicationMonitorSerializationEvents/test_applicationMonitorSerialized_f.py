"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorSerialized
    target = ApplicationMonitorTarget()
