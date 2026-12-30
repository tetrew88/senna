"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorIdentityUpdated
    target = DomicileMonitorTarget()