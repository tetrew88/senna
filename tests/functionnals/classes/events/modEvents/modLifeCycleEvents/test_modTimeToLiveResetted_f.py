"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_modTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModTimeToLiveResetted
    target = ModTarget()
