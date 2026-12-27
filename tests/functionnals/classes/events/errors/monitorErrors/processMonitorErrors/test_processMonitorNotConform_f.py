"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorNotConform
    target = ProcessMonitorTarget()
