"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorNotConform
    target = ApplicationMonitorTarget()
