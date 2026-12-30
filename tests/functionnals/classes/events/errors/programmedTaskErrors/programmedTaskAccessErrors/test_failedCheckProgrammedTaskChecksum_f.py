"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.failedCheckProgrammedTaskChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskChecksum
    target = ProgrammedTaskTarget()
