"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorChecksumVerified
    target = DomicileMonitorTarget()