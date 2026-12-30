"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskDescriptionUpdated
    target = ProgrammedTaskTarget()
