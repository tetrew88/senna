"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorActivated
    target = ModMonitorTarget()
