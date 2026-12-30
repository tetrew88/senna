"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorMetadataEvents.domicileMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorSourceNameUpdated
    target = DomicileMonitorTarget()