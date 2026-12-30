"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerSourceNameUpdated
    target = ProgrammedTaskManagerTarget()
