"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTimeToLiveUpdated
    target = ModTarget()
