"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.invalidDomicileMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidDomicileMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidDomicileMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidDomicileMonitorChecksum
    target = DomicileMonitorTarget()