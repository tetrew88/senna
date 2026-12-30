"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorNotConform
    target = DomicileMonitorTarget()