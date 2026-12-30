"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerDescriptionUpdated
    target = ProgrammedTaskManagerTarget()
