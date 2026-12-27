"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorAttributeNotConform
    target = NetworkMonitorTarget()
