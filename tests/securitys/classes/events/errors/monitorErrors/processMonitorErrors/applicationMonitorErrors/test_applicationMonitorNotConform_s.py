"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorNotConform
    target = ApplicationMonitorTarget()
