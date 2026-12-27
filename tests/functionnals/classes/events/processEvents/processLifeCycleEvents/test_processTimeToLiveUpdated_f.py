"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTimeToLiveUpdated
    target = ProcessTarget()
