"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorChecksumVerified
    target = ProgrammedTaskMonitorTarget()
