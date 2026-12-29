"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorStateEvents.applicationMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorActivated
    target = ApplicationMonitorTarget()
