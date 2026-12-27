"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorActivated
    target = MonitorTarget()
