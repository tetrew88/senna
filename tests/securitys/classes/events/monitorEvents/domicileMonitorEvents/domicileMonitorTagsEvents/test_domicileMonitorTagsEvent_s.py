"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTagsEvent
    target = DomicileMonitorTarget()