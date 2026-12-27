"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTimeToLiveResetted
    target = ProcessTarget()
