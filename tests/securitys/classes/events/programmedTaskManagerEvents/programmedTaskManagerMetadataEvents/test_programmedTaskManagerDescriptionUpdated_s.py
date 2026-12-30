"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerDescriptionUpdated
    target = ProgrammedTaskManagerTarget()
