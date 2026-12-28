"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTimeToLiveResetted
    target = ModTarget()
