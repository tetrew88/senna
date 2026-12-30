"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerChecksumVerified
    target = ProgrammedTaskManagerTarget()
