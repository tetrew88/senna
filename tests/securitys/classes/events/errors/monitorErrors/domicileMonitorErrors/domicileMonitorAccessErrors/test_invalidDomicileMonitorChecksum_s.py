"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.invalidDomicileMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidDomicileMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidDomicileMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidDomicileMonitorChecksum
    target = DomicileMonitorTarget()