"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskExtraDataUpdated
    target = ProgrammedTaskTarget()
