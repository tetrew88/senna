"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerExtraDataUpdated
    target = ProgrammedTaskManagerTarget()
