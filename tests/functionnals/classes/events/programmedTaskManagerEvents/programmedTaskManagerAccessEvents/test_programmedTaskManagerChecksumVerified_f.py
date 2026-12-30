"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerChecksumVerified
    target = ProgrammedTaskManagerTarget()
