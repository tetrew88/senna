"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCloneModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneModMonitor
    target = ModMonitorTarget()
