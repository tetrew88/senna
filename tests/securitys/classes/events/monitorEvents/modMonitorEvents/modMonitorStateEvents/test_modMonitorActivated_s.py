"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorActivated
    target = ModMonitorTarget()
