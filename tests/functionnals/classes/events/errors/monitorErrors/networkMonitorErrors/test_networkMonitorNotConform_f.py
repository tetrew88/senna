"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorNotConform
    target = NetworkMonitorTarget()
