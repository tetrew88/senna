"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorChecksumVerified
    target = ProgrammedTaskMonitorTarget()
