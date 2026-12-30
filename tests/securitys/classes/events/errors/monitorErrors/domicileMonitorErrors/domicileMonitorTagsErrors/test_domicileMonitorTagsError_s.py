"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.domicileMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorTagsError
    target = DomicileMonitorTarget()