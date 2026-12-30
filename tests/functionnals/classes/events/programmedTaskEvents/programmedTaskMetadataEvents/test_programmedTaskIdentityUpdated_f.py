"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskMetadataEvents.programmedTaskIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskIdentityUpdated
    target = ProgrammedTaskTarget()
