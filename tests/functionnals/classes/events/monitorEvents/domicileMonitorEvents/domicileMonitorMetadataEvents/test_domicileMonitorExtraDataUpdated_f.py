"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorExtraDataUpdated
    target = DomicileMonitorTarget()