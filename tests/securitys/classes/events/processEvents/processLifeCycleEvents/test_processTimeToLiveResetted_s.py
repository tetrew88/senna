"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTimeToLiveResetted
    target = ProcessTarget()
