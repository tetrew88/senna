"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorActivated
    target = MonitorTarget()
