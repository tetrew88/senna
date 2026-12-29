"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorActivated
    target = ApplicationMonitorTarget()
