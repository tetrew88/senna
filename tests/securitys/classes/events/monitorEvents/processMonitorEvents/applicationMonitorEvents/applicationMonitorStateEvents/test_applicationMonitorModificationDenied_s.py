"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorModificationDenied
    target = ApplicationMonitorTarget()
