"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMetadataEvent
    target = ProgrammedTaskTarget()
