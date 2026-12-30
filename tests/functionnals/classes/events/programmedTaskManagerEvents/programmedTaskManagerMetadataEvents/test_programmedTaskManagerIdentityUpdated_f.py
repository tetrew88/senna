"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerMetadataEvents.programmedTaskManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerIdentityUpdated
    target = ProgrammedTaskManagerTarget()
