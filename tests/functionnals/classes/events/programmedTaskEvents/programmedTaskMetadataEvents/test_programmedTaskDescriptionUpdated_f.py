"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskDescriptionUpdated
    target = ProgrammedTaskTarget()
