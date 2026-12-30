"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.domicileMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorTagsError
    target = DomicileMonitorTarget()