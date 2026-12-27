"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorAttributeNotConform
    target = NetworkMonitorTarget()
