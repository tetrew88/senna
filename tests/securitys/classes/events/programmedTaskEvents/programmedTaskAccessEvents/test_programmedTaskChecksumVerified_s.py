"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskChecksumVerified
    target = ProgrammedTaskTarget()
