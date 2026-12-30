"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerSourceNameUpdated
    target = ProgrammedTaskManagerTarget()
