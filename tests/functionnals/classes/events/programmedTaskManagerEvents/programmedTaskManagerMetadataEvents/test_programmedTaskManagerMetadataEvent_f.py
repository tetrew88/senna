"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerMetadataEvent
    target = ProgrammedTaskManagerTarget()
