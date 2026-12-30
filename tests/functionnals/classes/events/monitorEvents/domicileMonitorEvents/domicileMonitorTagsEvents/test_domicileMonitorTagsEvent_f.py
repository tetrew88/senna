"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorTagsEvent
    target = DomicileMonitorTarget()