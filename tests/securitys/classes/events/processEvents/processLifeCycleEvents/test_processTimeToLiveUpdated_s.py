"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTimeToLiveUpdated
    target = ProcessTarget()
