"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorChecksumVerified
    target = DomicileMonitorTarget()