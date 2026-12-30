"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.domicileMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorMetadataError
    target = DomicileMonitorTarget()