"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessCreated
    target = ProcessTarget()
