"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerExtraDataUpdated
    target = ProgrammedTaskManagerTarget()
