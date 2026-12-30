"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskIdentityUpdated
    target = ProgrammedTaskTarget()
