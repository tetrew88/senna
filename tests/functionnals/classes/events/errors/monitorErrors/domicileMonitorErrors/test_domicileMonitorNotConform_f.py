"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorNotConform
    target = DomicileMonitorTarget()