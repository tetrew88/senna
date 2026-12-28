"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModTimeToLiveUpdated
    target = ModTarget()
