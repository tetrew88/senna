"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorModificationDenied
    target = ProcessMonitorTarget()
