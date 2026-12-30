"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskSourceNameUpdated
    target = ProgrammedTaskTarget()
