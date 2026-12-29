"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorModificationDenied
    target = ModMonitorTarget()
