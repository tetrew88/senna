"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskSourceNameUpdated
    target = ProgrammedTaskTarget()
