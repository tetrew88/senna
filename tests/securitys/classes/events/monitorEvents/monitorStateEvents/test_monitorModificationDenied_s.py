"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorModificationDenied
    target = MonitorTarget()
