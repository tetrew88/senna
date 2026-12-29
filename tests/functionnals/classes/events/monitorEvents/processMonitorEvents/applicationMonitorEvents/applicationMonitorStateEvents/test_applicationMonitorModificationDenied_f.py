"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorModificationDenied
    target = ApplicationMonitorTarget()
