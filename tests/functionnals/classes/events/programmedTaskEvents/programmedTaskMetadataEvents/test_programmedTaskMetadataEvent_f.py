"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMetadataEvent
    target = ProgrammedTaskTarget()
