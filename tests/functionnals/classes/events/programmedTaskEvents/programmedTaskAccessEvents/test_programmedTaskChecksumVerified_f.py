"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskAccessEvents.programmedTaskChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskChecksumVerified
    target = ProgrammedTaskTarget()
