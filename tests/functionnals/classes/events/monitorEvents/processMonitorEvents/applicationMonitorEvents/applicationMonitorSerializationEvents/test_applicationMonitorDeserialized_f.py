"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorSerializationEvents.applicationMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorDeserialized
    target = ApplicationMonitorTarget()
