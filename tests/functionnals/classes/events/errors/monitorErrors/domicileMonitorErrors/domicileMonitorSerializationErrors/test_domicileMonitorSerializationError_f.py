"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.domicileMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorSerializationError
    target = DomicileMonitorTarget()