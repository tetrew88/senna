"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTagsUpdated
    target = DomicileMonitorTarget()