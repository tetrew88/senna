"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorModificationDenied
    target = MonitorTarget()
