"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorDescriptionUpdated
    target = DomicileMonitorTarget()