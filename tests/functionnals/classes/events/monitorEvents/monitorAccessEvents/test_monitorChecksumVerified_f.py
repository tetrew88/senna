"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorAccessEvents.monitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorChecksumVerified
    target = MonitorTarget()
