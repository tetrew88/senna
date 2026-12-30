"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorTagsEvents.domicileMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorTagsUpdated
    target = DomicileMonitorTarget()