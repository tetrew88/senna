"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.domicileMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorSerializationError
    target = DomicileMonitorTarget()