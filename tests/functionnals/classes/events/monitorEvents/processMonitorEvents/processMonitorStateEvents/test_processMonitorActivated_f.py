"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorActivated
    target = ProcessMonitorTarget()
