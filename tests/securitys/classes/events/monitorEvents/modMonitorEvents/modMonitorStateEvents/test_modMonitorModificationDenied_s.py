"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorModificationDenied
    target = ModMonitorTarget()
